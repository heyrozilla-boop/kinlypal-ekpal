/* Multi-format explainer player: native MP4/WebM video when configured, else Pixar storyboard with Indian-English/Hindi paused narration */
(function (global) {
  const DURATION_SEC = 30;

  const SCENE_FRAMES = {
    phone: [
      "/images/cat-listening-1.webp",
      "/images/slide-2.webp",
      "/images/cat-listening-1.webp",
      "/images/slide-2.webp",
    ],
    hospital: [
      "/images/cat-listening-1.webp",
      "/images/slide-2.webp",
      "/images/cat-hospital-1.webp",
      "/images/slide-3.webp",
    ],
    temple: [
      "/images/slide-1.webp",
      "/images/slide-2.webp",
      "/images/cat-temple-1.webp",
      "/images/slide-3.webp",
    ],
    shopping: [
      "/images/cat-listening-1.webp",
      "/images/slide-2.webp",
      "/images/cat-shopping-1.webp",
      "/images/cat-shopping-1.webp",
    ],
    city: [
      "/images/cat-listening-1.webp",
      "/images/slide-2.webp",
      "/images/cat-city-1.webp",
      "/images/cat-city-1.webp",
    ],
    park: [
      "/images/cat-elder-tech.webp",
      "/images/slide-2.webp",
      "/images/slide-1.webp",
      "/images/cat-elder-tech.webp",
    ],
  };

  const SPEAKERS = {
    amit: { nameEn: "Amit (Coordinator)", nameHi: "अमित (कोऑर्डिनेटर)", pitch: 0.94 },
    meera: { nameEn: "Meera (Companion)", nameHi: "मीरा (साथी)", pitch: 1.05 },
    sharma: { nameEn: "Mr. Sharma", nameHi: "शर्मा जी", pitch: 0.9 },
    priya: { nameEn: "Priya (Client)", nameHi: "प्रिया (ग्राहक)", pitch: 1.03 },
  };

  function escapeHtml(text) {
    const d = document.createElement("div");
    d.textContent = text == null ? "" : String(text);
    return d.innerHTML;
  }

  function pickHumanVoice(lang) {
    if (!("speechSynthesis" in window)) return null;
    const voices = window.speechSynthesis.getVoices() || [];
    if (!voices.length) return null;

    if (lang === "hi") {
      return (
        voices.find((v) => /hi[-_]IN/i.test(v.lang) && /natural|neural|google|lekha|swara|madhur/i.test(v.name)) ||
        voices.find((v) => /hi[-_]IN/i.test(v.lang)) ||
        null
      );
    }

    // Prefer natural Indian English voices first (Rishi, Veena, Neerja, Prabhat, Heera, Google en-IN)
    return (
      voices.find((v) => /en[-_]IN/i.test(v.lang) && /natural|neural|google|neerja|prabhat|rishi|veena|heera|ravi/i.test(v.name)) ||
      voices.find((v) => /en[-_]IN/i.test(v.lang)) ||
      voices.find((v) => /india/i.test(v.name)) ||
      voices.find((v) => /en[-_]GB/i.test(v.lang) && /natural|neural|google/i.test(v.name)) ||
      null
    );
  }

  function createExplainerPlayer(containerEl, getCategories, getLang) {
    let activeIdx = 0;
    let elapsed = 0;
    let playing = true;
    let voiceOn = false;
    let lastSpokenKey = "";
    let lastRenderedSceneKey = "";
    let lastTs = null;
    let rafId = null;
    let speechTimer = null;
    let speechSessionId = 0;

    if ("speechSynthesis" in window) {
      window.speechSynthesis.getVoices();
      if ("onvoiceschanged" in window.speechSynthesis) {
        window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
      }
    }

    containerEl.innerHTML = `
      <div class="reel-list" id="reelTabs"></div>
      <div class="reel-stage" id="reelStageBox">
        <div class="cine-viewport" id="cineViewport" role="button" tabindex="0" aria-label="Toggle Play or Pause">
          <div id="cineSlides"></div>
          <video id="cineNativeVideo" class="cine-native-video" playsinline webkit-playsinline controls style="display:none;"></video>
          <div class="cine-vignette" id="cineVignette"></div>
          <div class="cine-top-hud" id="cineTopHud">
            <div class="cine-top-row">
              <span class="cine-title-txt" id="cineTitleTxt"></span>
              <span class="cine-beat-pill" id="cineBeatPill"></span>
            </div>
            <div class="cine-pips" id="cinePips"></div>
          </div>
          <div class="cine-activity-toast" id="cineToast">
            <span class="cine-pulse-dot"></span>
            <span id="cineToastTxt"></span>
          </div>
          <div class="cine-pause-badge" id="cinePauseBadge" style="display:none;">⏸ PAUSED</div>
          <div class="cine-sub-bar" id="cineSubBar">
            <div class="cine-sub-head">
              <span id="cineSpeakerName"></span>
              <div class="cine-eq" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
            </div>
            <div class="cine-sub-text" id="cineSubText"></div>
          </div>
        </div>
        <div class="reel-controls" id="cineCustomControls">
          <button class="reel-play-btn" id="reelPlayBtn" type="button">Pause</button>
          <button class="reel-voice-btn" id="reelVoiceBtn" type="button">🔊 Enable Voice</button>
          <div class="reel-progress-wrap" id="reelTrack"><div class="reel-progress-bar" id="reelBar"></div></div>
          <span class="reel-time" id="reelTime">0:00 / 0:30</span>
        </div>
      </div>
    `;

    const tabsEl = containerEl.querySelector("#reelTabs");
    const stageBox = containerEl.querySelector("#reelStageBox");
    const viewportEl = containerEl.querySelector("#cineViewport");
    const slidesEl = containerEl.querySelector("#cineSlides");
    const nativeVideoEl = containerEl.querySelector("#cineNativeVideo");
    const vignetteEl = containerEl.querySelector("#cineVignette");
    const topHudEl = containerEl.querySelector("#cineTopHud");
    const titleTxtEl = containerEl.querySelector("#cineTitleTxt");
    const beatPillEl = containerEl.querySelector("#cineBeatPill");
    const pipsEl = containerEl.querySelector("#cinePips");
    const toastEl = containerEl.querySelector("#cineToast");
    const toastTxtEl = containerEl.querySelector("#cineToastTxt");
    const pauseBadgeEl = containerEl.querySelector("#cinePauseBadge");
    const subBarEl = containerEl.querySelector("#cineSubBar");
    const speakerEl = containerEl.querySelector("#cineSpeakerName");
    const subTextEl = containerEl.querySelector("#cineSubText");
    const customControlsEl = containerEl.querySelector("#cineCustomControls");
    const playBtn = containerEl.querySelector("#reelPlayBtn");
    const voiceBtn = containerEl.querySelector("#reelVoiceBtn");
    const trackEl = containerEl.querySelector("#reelTrack");
    const barEl = containerEl.querySelector("#reelBar");
    const timeEl = containerEl.querySelector("#reelTime");

    function stopSpeech(resetKey) {
      speechSessionId += 1;
      if (speechTimer) {
        clearTimeout(speechTimer);
        speechTimer = null;
      }
      if ("speechSynthesis" in window) {
        try {
          window.speechSynthesis.cancel();
        } catch (_) {}
      }
      if (resetKey) lastSpokenKey = "";
    }

    function speakWithPauses(text, lang, pitch) {
      if (!("speechSynthesis" in window)) return;
      stopSpeech(false);
      const mySession = speechSessionId;
      const chunks = String(text || "")
        .split(/(?<=[,.;!?—।])\s+/)
        .map((c) => c.trim())
        .filter(Boolean);
      const voice = pickHumanVoice(lang);
      let idx = 0;

      function nextChunk() {
        if (mySession !== speechSessionId || !playing || !voiceOn || idx >= chunks.length) return;
        const u = new SpeechSynthesisUtterance(chunks[idx]);
        u.lang = lang === "hi" ? "hi-IN" : "en-IN";
        if (voice) u.voice = voice;
        u.rate = lang === "hi" ? 0.92 : 0.89;
        u.pitch = pitch;
        u.onend = () => {
          if (mySession !== speechSessionId || !playing || !voiceOn) return;
          idx += 1;
          if (idx < chunks.length) {
            speechTimer = setTimeout(nextChunk, 340);
          }
        };
        u.onerror = () => {
          idx += 1;
          if (idx < chunks.length && mySession === speechSessionId && playing && voiceOn) {
            speechTimer = setTimeout(nextChunk, 200);
          }
        };
        window.speechSynthesis.speak(u);
      }

      nextChunk();
    }

    function speakScene(sceneIdx) {
      if (!voiceOn || !playing || !("speechSynthesis" in window)) return;
      const lang = getLang();
      const cats = getCategories();
      const reel = cats[activeIdx] || cats[0];
      if (!reel || !reel.scenes || !reel.scenes[sceneIdx]) return;
      const key = `${reel.id}-${sceneIdx}-${lang}`;
      if (key === lastSpokenKey) return;
      lastSpokenKey = key;
      const scene = reel.scenes[sceneIdx];
      const text = lang === "hi" ? scene.lineHi : scene.lineEn;
      const pitch = (SPEAKERS[scene.speaker] || SPEAKERS.amit).pitch;
      speakWithPauses(text, lang, pitch);
    }

    function renderTabs() {
      const lang = getLang();
      const cats = getCategories();
      if (activeIdx >= cats.length) activeIdx = 0;
      tabsEl.innerHTML = cats
        .map(
          (r, i) => `
          <button type="button" class="reel-tab ${i === activeIdx ? "active" : ""}" data-reel="${i}">
            <div class="reel-tab-meta"><span>${escapeHtml(r.icon || "🎬")} ${escapeHtml(lang === "hi" ? r.tagHi : r.tagEn)}</span><span>▶</span></div>
            <div style="font-weight:700; font-size:0.92rem;">${escapeHtml(lang === "hi" ? r.titleHi : r.titleEn)}</div>
          </button>`
        )
        .join("");
      tabsEl.querySelectorAll("[data-reel]").forEach((b) => {
        b.onclick = () => {
          activeIdx = Number(b.dataset.reel);
          elapsed = 0;
          playing = true;
          stopSpeech(true);
          lastRenderedSceneKey = "";
          renderTabs();
          renderStage();
        };
      });
    }

    function getActivityLabel(prop, sceneIdx, lang) {
      if (sceneIdx === 0) return lang === "hi" ? "📞 कॉल और मदद का अनुरोध" : "📞 Connecting Call & Request";
      if (sceneIdx === 1) return lang === "hi" ? "✓ सत्यापित साथी का चुनाव" : "✓ Verified Companion Matched";
      if (sceneIdx === 3) return lang === "hi" ? "✓ व्हाट्सएप परिवार अपडेट भेजा गया" : "✓ WhatsApp Family Update Sent";
      const act = {
        phone: lang === "hi" ? "🎧 सक्रिय व शांत बातचीत जारी" : "🎧 Active Empathetic Call",
        hospital: lang === "hi" ? "🏥 अस्पताल ओपीडी व फ़ाइल सहयोग" : "🏥 Hospital OPD & File Escort",
        temple: lang === "hi" ? "🛕 सुरक्षित मंदिर दर्शन यात्रा" : "🛕 Safe Temple Darshan Visit",
        shopping: lang === "hi" ? "🛍️ शादी बाज़ार शॉपिंग साथी" : "🛍️ Wedding Market Shopping Buddy",
        city: lang === "hi" ? "🌆 नया शहर गाइड व सुरक्षित साथ" : "🌆 City Guide & Trusted Plus-One",
        park: lang === "hi" ? "☕ सैर, चाय व स्मार्टफ़ोन मदद" : "☕ Walk, Chai & Video-Call Help",
      };
      return act[prop] || act.phone;
    }

    function togglePlayPause() {
      playing = !playing;
      if (!playing) {
        stopSpeech(true);
      }
      renderStage();
    }

    function renderStage() {
      const lang = getLang();
      const cats = getCategories();
      const reel = cats[activeIdx] || cats[0];
      if (!reel) return;

      const mp4Url = (reel.videoUrl || "").trim();
      if (mp4Url) {
        stopSpeech(true);
        slidesEl.style.display = "none";
        vignetteEl.style.display = "none";
        topHudEl.style.display = "none";
        toastEl.style.display = "none";
        subBarEl.style.display = "none";
        pauseBadgeEl.style.display = "none";
        customControlsEl.style.display = "none";
        nativeVideoEl.style.display = "block";
        if (nativeVideoEl.getAttribute("src") !== mp4Url) {
          nativeVideoEl.setAttribute("src", mp4Url);
          nativeVideoEl.load();
        }
        return;
      }

      if (nativeVideoEl.style.display !== "none") {
        nativeVideoEl.pause();
        nativeVideoEl.style.display = "none";
        slidesEl.style.display = "block";
        vignetteEl.style.display = "block";
        topHudEl.style.display = "flex";
        subBarEl.style.display = "block";
        customControlsEl.style.display = "flex";
      }

      if (!reel.scenes || !reel.scenes.length) return;
      const sceneCount = reel.scenes.length;
      const sceneDuration = DURATION_SEC / sceneCount;
      const sceneIdx = Math.min(sceneCount - 1, Math.floor(elapsed / sceneDuration));
      const localT = (elapsed % sceneDuration) / sceneDuration;
      const scene = reel.scenes[sceneIdx];
      const frames = SCENE_FRAMES[reel.prop || "phone"] || SCENE_FRAMES.phone;

      if (playing) speakScene(sceneIdx);
      stageBox.classList.toggle("cine-stage-paused", !playing);
      pauseBadgeEl.style.display = playing ? "none" : "inline-flex";
      pauseBadgeEl.textContent = lang === "hi" ? "⏸ रोका गया" : "⏸ PAUSED";

      const deckKey = `${reel.id}-${lang}`;
      if (slidesEl.dataset.deckKey !== deckKey) {
        slidesEl.dataset.deckKey = deckKey;
        slidesEl.innerHTML = frames
          .map(
            (src, idx) => `
            <div class="cine-frame ${idx === sceneIdx ? "active" : ""}" data-cframe="${idx}">
              <img class="cine-img cine-motion-${idx % 4}" src="${escapeHtml(src)}" alt="${escapeHtml(lang === "hi" ? reel.titleHi : reel.titleEn)}" loading="eager" />
            </div>`
          )
          .join("");
        pipsEl.innerHTML = reel.scenes
          .map((_, idx) => `<div class="cine-pip"><div class="cine-pip-fill" data-cpip="${idx}"></div></div>`)
          .join("");
      }

      const sceneKey = `${reel.id}-${sceneIdx}-${lang}`;
      if (sceneKey !== lastRenderedSceneKey) {
        lastRenderedSceneKey = sceneKey;
        slidesEl.querySelectorAll("[data-cframe]").forEach((el) => {
          const isAct = Number(el.dataset.cframe) === sceneIdx;
          el.classList.toggle("active", isAct);
          if (isAct) {
            const img = el.querySelector(".cine-img");
            if (img) {
              img.style.animation = "none";
              void img.offsetWidth;
              img.style.animation = "";
            }
          }
        });
        titleTxtEl.textContent = lang === "hi" ? reel.titleHi : reel.titleEn;
        beatPillEl.textContent = scene.badge || "";
        toastTxtEl.textContent = getActivityLabel(reel.prop || "phone", sceneIdx, lang);
        toastEl.style.display = "inline-flex";

        const sp = SPEAKERS[scene.speaker] || SPEAKERS.amit;
        speakerEl.textContent = lang === "hi" ? sp.nameHi : sp.nameEn;
        subTextEl.textContent = lang === "hi" ? scene.lineHi : scene.lineEn;
      }

      pipsEl.querySelectorAll("[data-cpip]").forEach((pip) => {
        const idx = Number(pip.dataset.cpip);
        pip.style.width = idx < sceneIdx ? "100%" : idx === sceneIdx ? `${localT * 100}%` : "0%";
      });

      const pct = Math.min(100, (elapsed / DURATION_SEC) * 100);
      barEl.style.width = `${pct}%`;
      const secs = Math.floor(elapsed);
      timeEl.textContent = `0:${String(secs).padStart(2, "0")} / 0:${DURATION_SEC}`;
      playBtn.textContent = playing ? (lang === "hi" ? "⏸ रोकें" : "⏸ Pause") : lang === "hi" ? "▶ चलाएँ" : "▶ Play";
      voiceBtn.classList.toggle("active", voiceOn);
      voiceBtn.textContent = voiceOn
        ? lang === "hi" ? "🔊 आवाज़ चालू" : "🔊 Voice On"
        : lang === "hi" ? "🔇 आवाज़ चालू करें" : "🔇 Enable Voice (Indian EN/HI)";
    }

    function tick(ts) {
      if (lastTs == null) lastTs = ts;
      const dt = Math.min(0.25, (ts - lastTs) / 1000);
      lastTs = ts;
      if (playing && nativeVideoEl.style.display === "none") {
        elapsed = (elapsed + dt) % DURATION_SEC;
        renderStage();
      }
      rafId = requestAnimationFrame(tick);
    }

    playBtn.onclick = (e) => {
      e.stopPropagation();
      togglePlayPause();
    };

    viewportEl.onclick = () => {
      if (nativeVideoEl.style.display === "none") togglePlayPause();
    };

    voiceBtn.onclick = (e) => {
      e.stopPropagation();
      voiceOn = !voiceOn;
      stopSpeech(true);
      renderStage();
    };

    trackEl.onclick = (e) => {
      e.stopPropagation();
      const rect = trackEl.getBoundingClientRect();
      const ratio = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
      elapsed = ratio * DURATION_SEC;
      stopSpeech(true);
      lastRenderedSceneKey = "";
      renderStage();
    };

    renderTabs();
    renderStage();
    rafId = requestAnimationFrame(tick);

    return {
      selectById(id, enableVoice = false) {
        const cats = getCategories();
        const found = cats.findIndex((c) => c.id === id);
        if (found >= 0) activeIdx = found;
        elapsed = 0;
        playing = true;
        if (enableVoice) voiceOn = true;
        stopSpeech(true);
        lastRenderedSceneKey = "";
        renderTabs();
        renderStage();
      },
      refresh() {
        stopSpeech(true);
        lastRenderedSceneKey = "";
        renderTabs();
        renderStage();
      },
      destroy() {
        stopSpeech(true);
        cancelAnimationFrame(rafId);
      },
    };
  }

  global.createExplainerPlayer = createExplainerPlayer;
})(window);

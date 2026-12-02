/* Minimal ISO/IEC 18004 QR Code SVG generator (byte mode, Versions 1-4). */
(function (global) {
  const EXP = new Uint8Array(512);
  const LOG = new Uint8Array(256);
  let x = 1;
  for (let i = 0; i < 255; i++) {
    EXP[i] = x;
    LOG[x] = i;
    x <<= 1;
    if (x & 0x100) x ^= 0x11d;
  }
  for (let i = 255; i < 512; i++) EXP[i] = EXP[i - 255];

  function gfMul(a, b) {
    if (a === 0 || b === 0) return 0;
    return EXP[LOG[a] + LOG[b]];
  }

  function rsGenerator(ecCount) {
    let poly = [1];
    for (let i = 0; i < ecCount; i++) {
      const next = new Array(poly.length + 1).fill(0);
      const factor = EXP[i];
      for (let j = 0; j < poly.length; j++) {
        next[j] ^= poly[j];
        next[j + 1] ^= gfMul(poly[j], factor);
      }
      poly = next;
    }
    return poly;
  }

  function rsEncode(data, ecCount) {
    const gen = rsGenerator(ecCount);
    const res = new Array(data.length + ecCount).fill(0);
    for (let i = 0; i < data.length; i++) res[i] = data[i];
    for (let i = 0; i < data.length; i++) {
      const coef = res[i];
      if (coef !== 0) {
        for (let j = 0; j < gen.length; j++) {
          res[i + j] ^= gfMul(gen[j], coef);
        }
      }
    }
    return res.slice(data.length);
  }

  const SPECS = [
    { version: 1, size: 21, dataCw: 16, ecCw: 10, eccBits: 0, align: [] },
    { version: 2, size: 25, dataCw: 28, ecCw: 16, eccBits: 0, align: [6, 18] },
    { version: 3, size: 29, dataCw: 44, ecCw: 26, eccBits: 0, align: [6, 22] },
    { version: 4, size: 33, dataCw: 80, ecCw: 20, eccBits: 1, align: [6, 26] },
  ];

  function buildCodewords(bytes, spec) {
    const bits = [];
    const pushBits = (val, len) => {
      for (let i = len - 1; i >= 0; i--) bits.push((val >> i) & 1);
    };
    pushBits(0b0100, 4);
    pushBits(bytes.length, 8);
    for (const b of bytes) pushBits(b, 8);
    const maxBits = spec.dataCw * 8;
    for (let i = 0; i < 4 && bits.length < maxBits; i++) bits.push(0);
    while (bits.length % 8 !== 0) bits.push(0);

    const data = [];
    for (let i = 0; i < bits.length; i += 8) {
      let v = 0;
      for (let j = 0; j < 8; j++) v = (v << 1) | bits[i + j];
      data.push(v);
    }
    const pads = [0xec, 0x11];
    let p = 0;
    while (data.length < spec.dataCw) {
      data.push(pads[p % 2]);
      p++;
    }
    const ec = rsEncode(data, spec.ecCw);
    return data.concat(ec);
  }

  function formatBits(eccBits, mask) {
    const data = (eccBits << 3) | mask;
    let rem = data << 10;
    for (let i = 14; i >= 10; i--) {
      if ((rem >> i) & 1) rem ^= 0x537 << (i - 10);
    }
    return ((data << 10) | rem) ^ 0x5412;
  }

  function encodeQR(text) {
    const bytes = new TextEncoder().encode(text);
    const spec = SPECS.find((s) => bytes.length <= s.dataCw - 2);
    if (!spec) throw new Error("Text too long for QR v1-v4");
    const n = spec.size;
    const grid = Array.from({ length: n }, () => new Array(n).fill(0));
    const reserved = Array.from({ length: n }, () => new Array(n).fill(false));

    function setMod(r, c, val) {
      grid[r][c] = val ? 1 : 0;
      reserved[r][c] = true;
    }

    function placeFinder(r0, c0) {
      for (let r = -1; r <= 7; r++) {
        for (let c = -1; c <= 7; c++) {
          const rr = r0 + r;
          const cc = c0 + c;
          if (rr < 0 || rr >= n || cc < 0 || cc >= n) continue;
          const inBox = r >= 0 && r <= 6 && c >= 0 && c <= 6;
          const dark =
            inBox &&
            (r === 0 || r === 6 || c === 0 || c === 6 || (r >= 2 && r <= 4 && c >= 2 && c <= 4));
          setMod(rr, cc, dark);
        }
      }
    }

    placeFinder(0, 0);
    placeFinder(0, n - 7);
    placeFinder(n - 7, 0);

    for (const r0 of spec.align) {
      for (const c0 of spec.align) {
        if (reserved[r0][c0]) continue;
        for (let dr = -2; dr <= 2; dr++) {
          for (let dc = -2; dc <= 2; dc++) {
            const dark = Math.max(Math.abs(dr), Math.abs(dc)) !== 1;
            setMod(r0 + dr, c0 + dc, dark);
          }
        }
      }
    }

    for (let i = 8; i < n - 8; i++) {
      if (!reserved[6][i]) setMod(6, i, i % 2 === 0);
      if (!reserved[i][6]) setMod(i, 6, i % 2 === 0);
    }

    setMod(n - 8, 8, 1);

    const fmtCoordsA = [
      [8, 0], [8, 1], [8, 2], [8, 3], [8, 4], [8, 5], [8, 7], [8, 8],
      [7, 8], [5, 8], [4, 8], [3, 8], [2, 8], [1, 8], [0, 8],
    ];
    const fmtCoordsB = [
      [n - 1, 8], [n - 2, 8], [n - 3, 8], [n - 4, 8], [n - 5, 8], [n - 6, 8], [n - 7, 8],
      [8, n - 8], [8, n - 7], [8, n - 6], [8, n - 5], [8, n - 4], [8, n - 3], [8, n - 2], [8, n - 1],
    ];
    for (const [r, c] of fmtCoordsA) reserved[r][c] = true;
    for (const [r, c] of fmtCoordsB) reserved[r][c] = true;

    const codewords = buildCodewords(bytes, spec);
    const bitStream = [];
    for (const cw of codewords) {
      for (let i = 7; i >= 0; i--) bitStream.push((cw >> i) & 1);
    }

    let idx = 0;
    let up = true;
    for (let col = n - 1; col > 0; col -= 2) {
      if (col === 6) col--;
      for (let step = 0; step < n; step++) {
        const r = up ? n - 1 - step : step;
        for (const c of [col, col - 1]) {
          if (!reserved[r][c]) {
            grid[r][c] = idx < bitStream.length ? bitStream[idx++] : 0;
          }
        }
      }
      up = !up;
    }

    const masks = [
      (r, c) => (r + c) % 2 === 0,
      (r) => r % 2 === 0,
      (_, c) => c % 3 === 0,
      (r, c) => (r + c) % 3 === 0,
      (r, c) => (Math.floor(r / 2) + Math.floor(c / 3)) % 2 === 0,
      (r, c) => ((r * c) % 2) + ((r * c) % 3) === 0,
      (r, c) => (((r * c) % 2) + ((r * c) % 3)) % 2 === 0,
      (r, c) => (((r + c) % 2) + ((r * c) % 3)) % 2 === 0,
    ];

    let bestMask = 0;
    let bestScore = Infinity;
    let bestGrid = null;

    for (let m = 0; m < 8; m++) {
      const candidate = grid.map((row, r) =>
        row.map((val, c) => (reserved[r][c] ? val : val ^ (masks[m](r, c) ? 1 : 0)))
      );
      const fb = formatBits(spec.eccBits, m);
      for (let i = 0; i < 15; i++) {
        const bit = (fb >> (14 - i)) & 1;
        candidate[fmtCoordsA[i][0]][fmtCoordsA[i][1]] = bit;
        candidate[fmtCoordsB[i][0]][fmtCoordsB[i][1]] = bit;
      }
      let score = 0;
      for (let r = 0; r < n; r++) {
        let run = 1;
        for (let c = 1; c < n; c++) {
          if (candidate[r][c] === candidate[r][c - 1]) run++;
          else {
            if (run >= 5) score += 3 + (run - 5);
            run = 1;
          }
        }
        if (run >= 5) score += 3 + (run - 5);
      }
      for (let c = 0; c < n; c++) {
        let run = 1;
        for (let r = 1; r < n; r++) {
          if (candidate[r][c] === candidate[r - 1][c]) run++;
          else {
            if (run >= 5) score += 3 + (run - 5);
            run = 1;
          }
        }
        if (run >= 5) score += 3 + (run - 5);
      }
      if (score < bestScore) {
        bestScore = score;
        bestMask = m;
        bestGrid = candidate;
      }
    }

    return bestGrid;
  }

  function renderQrSvg(text, darkColor = "#111111", lightColor = "#ffffff", sizePx = 116) {
    const matrix = encodeQR(text);
    const n = matrix.length;
    const quiet = 2;
    const total = n + quiet * 2;
    let rects = `<rect width="${total}" height="${total}" fill="${lightColor}"/>`;
    for (let r = 0; r < n; r++) {
      for (let c = 0; c < n; c++) {
        if (matrix[r][c]) {
          rects += `<rect x="${c + quiet}" y="${r + quiet}" width="1" height="1" fill="${darkColor}"/>`;
        }
      }
    }
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${total} ${total}" width="${sizePx}" height="${sizePx}" shape-rendering="crispEdges">${rects}</svg>`;
  }

  global.renderQrSvg = renderQrSvg;
})(window);

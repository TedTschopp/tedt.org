// Print the creature on the sheet, leaving uninked paper transparent.
(() => {
    const frame = document.getElementById('gw-illustration');
    if (!frame) return;

    const image = frame.querySelector('img');
    const canvas = frame.querySelector('canvas');
    const toggle = document.querySelector('.gw-art-toggle');

    function drawDots() {
        const ctx = canvas.getContext('2d');
        if (!ctx) return false;

        // Sample one tone per pin. Limit tall drawings as well as wide paintings.
        const scale = Math.min(156 / image.naturalWidth, 360 / image.naturalHeight);
        const cols = Math.max(1, Math.round(image.naturalWidth * scale));
        const rows = Math.max(1, Math.round(image.naturalHeight * scale));
        canvas.width = cols;
        canvas.height = rows;
        ctx.fillStyle = 'white';
        ctx.fillRect(0, 0, cols, rows);
        ctx.imageSmoothingQuality = 'high';
        ctx.drawImage(image, 0, 0, cols, rows);

        const pixels = ctx.getImageData(0, 0, cols, rows).data;
        const tones = new Uint8ClampedArray(cols * rows);
        const histogram = new Uint32Array(256);
        for (let i = 0; i < tones.length; i++) {
            const j = 4 * i;
            tones[i] = 0.2126 * pixels[j] + 0.7152 * pixels[j + 1] + 0.0722 * pixels[j + 2];
            histogram[tones[i]]++;
        }

        // Stretch the middle 95% of tones to recover detail in dark paintings.
        // Keep a minimum range for ink drawings with large white backgrounds.
        function percentile(fraction) {
            let remaining = tones.length * fraction;
            return histogram.findIndex(count => (remaining -= count) <= 0);
        }
        const black = Math.min(64, percentile(0.025));
        const white = Math.max(120, percentile(0.975));

        // A 4x4 Bayer pattern staggers the strikes in lighter areas. Draw at
        // higher resolution so the individual dots stay round on dense screens.
        const bayer = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
        const pitch = 4;
        canvas.width = cols * pitch;
        canvas.height = rows * pitch;
        ctx.scale(pitch, pitch);
        ctx.fillStyle = '#111';
        let printed = false;
        for (let y = 0; y < rows; y++) {
            for (let x = 0; x < cols; x++) {
                const tone = (tones[y * cols + x] - black) / (white - black);
                const ink = 1 - Math.pow(Math.max(0, Math.min(1, tone)), 0.85);
                const threshold = bayer[(y % 4) * 4 + (x % 4)];
                // Vary coverage by up to 18% without marking the white paper.
                const coverage = ink + 0.18 * (1 - threshold / 7.5);
                if (coverage <= 0.18) continue;
                const radius = 0.55 * Math.sqrt(Math.min(1, coverage));
                ctx.beginPath();
                ctx.arc(x + 0.5, y + 0.5, radius, 0, 2 * Math.PI);
                ctx.fill();
                printed = true;
            }
        }
        return printed;
    }

    function toggleArtwork() {
        const printed = frame.classList.toggle('is-printed');
        toggle.textContent = printed ? 'Show original art' : 'Show dot matrix';
    }

    function printImage() {
        image.removeEventListener('error', imageUnavailable);
        try {
            if (!drawDots()) return;
        } catch {
            // Canvas readback can be blocked. Leave the real image visible.
            return;
        }
        frame.classList.add('is-printed');
        frame.style.cursor = 'pointer';
        frame.addEventListener('click', toggleArtwork);
        toggle.addEventListener('click', toggleArtwork);
        toggle.hidden = false;
    }

    function imageUnavailable() {
        image.removeEventListener('load', printImage);
        const number = Math.floor(Math.random() * 12) + 1;
        image.removeAttribute('srcset');
        image.alt = '';
        image.src = '/RPG/MCC-GW/images/Monster-Manual/Creature Image Error ' + number + '.png';
        document.getElementById('image-error-message').textContent = 'Creature illustration unavailable.';
    }

    if (image.complete) {
        if (image.naturalWidth) printImage();
        else imageUnavailable();
    } else {
        image.addEventListener('load', printImage, { once: true });
        image.addEventListener('error', imageUnavailable, { once: true });
    }
})();

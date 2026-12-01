#!/usr/bin/env node
/**
 * Recolor 3D contribution SVGs to match the titoMake design system.
 * Reads the raw SVGs from github-profile-3d-contrib and applies
 * custom colors for dark and light mode variants.
 */

const fs = require('fs');
const path = require('path');

// Parse args
const args = process.argv.slice(2);
const opts = {};
for (let i = 0; i < args.length; i += 2) {
    opts[args[i].replace(/^--/, '')] = args[i + 1];
}

function recolorSvg(svgContent, colors) {
    let result = svgContent;

    // Replace background colors
    result = result.replace(/#e6edf3/gi, colors.bg);
    result = result.replace(/#f0f6fc/gi, colors.surface);

    // Replace border/edge colors
    result = result.replace(/#dde1e6/gi, colors.border);
    result = result.replace(/#d9dee3/gi, colors.border);

    // Replace text colors
    result = result.replace(/#57606a/gi, colors.text);
    result = result.replace(/#6e7781/gi, colors.text);
    result = result.replace(/#8250df/gi, colors.accent);

    // Replace contribution level colors (GitHub default -> custom)
    // Dark mode: levels 0-4
    if (colors.bg === '#0d1117') {
        result = result.replace(/#161b22/gi, colors.surface);
        result = result.replace(/#0e4429/gi, '#0e4429');
        result = result.replace(/#006d32/gi, '#006d32');
        result = result.replace(/#26a641/gi, '#26a641');
        result = result.replace(/#6ee7a0/gi, colors.accent);
        result = result.replace(/#39d353/gi, colors.accent);
    }

    // Light mode: levels 0-4
    if (colors.bg === '#ffffff') {
        result = result.replace(/#ebedf0/gi, colors.surface);
        result = result.replace(/#9be9a8/gi, '#9be9a8');
        result = result.replace(/#40c463/gi, '#40c463');
        result = result.replace(/#30a14e/gi, '#30a14e');
        result = result.replace(/#216e39/gi, colors.accent);
    }

    return result;
}

const darkColors = {
    bg: opts['dark-bg'] || '#0d1117',
    surface: opts['dark-surface'] || '#161b22',
    border: opts['dark-border'] || '#30363d',
    accent: opts['dark-accent'] || '#6ee7a0',
    text: opts['dark-text'] || '#8b949e',
};

const lightColors = {
    bg: opts['light-bg'] || '#ffffff',
    surface: opts['light-surface'] || '#f6f8fa',
    border: opts['light-border'] || '#d0d7de',
    accent: opts['light-accent'] || '#1a7f37',
    text: opts['light-text'] || '#656d76',
};

// Process dark variant
const darkInput = opts['input-dark'] || 'profile-3d-contrib.svg';
const darkOutput = opts['output-dark'] || 'assets/contribution-dark.svg';

if (fs.existsSync(darkInput)) {
    const svg = fs.readFileSync(darkInput, 'utf-8');
    const recolored = recolorSvg(svg, darkColors);
    fs.mkdirSync(path.dirname(darkOutput), { recursive: true });
    fs.writeFileSync(darkOutput, recolored);
    console.log(`Dark variant: ${darkInput} -> ${darkOutput}`);
} else {
    console.log(`Dark input not found: ${darkInput}`);
}

// Process light variant
const lightInput = opts['input-light'] || 'profile-3d-contrib-light.svg';
const lightOutput = opts['output-light'] || 'assets/contribution-light.svg';

if (fs.existsSync(lightInput)) {
    const svg = fs.readFileSync(lightInput, 'utf-8');
    const recolored = recolorSvg(svg, lightColors);
    fs.mkdirSync(path.dirname(lightOutput), { recursive: true });
    fs.writeFileSync(lightOutput, recolored);
    console.log(`Light variant: ${lightInput} -> ${lightOutput}`);
} else {
    console.log(`Light input not found: ${lightInput}`);
}

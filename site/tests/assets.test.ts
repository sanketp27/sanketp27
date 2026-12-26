import { describe, it, expect } from 'vitest';
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';

const cards = [
  'nischay.png',
  'fillwise.png',
  'aiden.png',
  'data-quality-monitor.png',
  'cbir.png',
  'tarmic-pharma.png',
  'medlog.png',
];

function getDims(file: string): { w: number; h: number } {
  const out = execFileSync('sips', ['-g', 'pixelWidth', '-g', 'pixelHeight', file], {
    encoding: 'utf8',
  });
  const w = Number(out.match(/pixelWidth:\s*(\d+)/)?.[1]);
  const h = Number(out.match(/pixelHeight:\s*(\d+)/)?.[1]);
  return { w, h };
}

describe('project showcase image dimensions', () => {
  it('matches 3:4 portrait ratio (585x780) for all project cards', () => {
    for (const name of cards) {
      const full = resolve('public/images/projects', name);
      expect(existsSync(full), `missing ${name}`).toBe(true);
      const { w, h } = getDims(full);
      expect(Math.abs(w / h - 585 / 780)).toBeLessThan(0.01);
      expect(w).toBeGreaterThanOrEqual(585);
    }
  });

  it('matches 672x431 wide banner ratio for hero-featured-wide.png', () => {
    const full = resolve('public/images/projects/hero-featured-wide.png');
    expect(existsSync(full)).toBe(true);
    const { w, h } = getDims(full);
    expect(Math.abs(w / h - 672 / 431)).toBeLessThan(0.02);
    expect(w).toBeGreaterThanOrEqual(672);
  });
});

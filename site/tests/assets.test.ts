import { describe, it, expect } from 'vitest';
import sharp from 'sharp';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';

const cards = [
  'nischay.png',
  'fillwise.png',
  'aiden.png',
  'automations.png',
  'mintflow.png',
  'data-quality-monitor.png',
  'cbir.png',
  'inferlab.png',
  'sitevoice.png',
  'tarmic-pharma.png',
  'medlog.png',
];

async function getDims(file: string): Promise<{ w: number; h: number }> {
  const meta = await sharp(file).metadata();
  return { w: meta.width ?? 0, h: meta.height ?? 0 };
}

const skillCards = [
  'nvidia.png',
  'microsoft-azure.png',
  'google-cloud.png',
  'oracle-oci.png',
  'applied-ai-stack.png',
  'llm-ops.png',
];

describe('project showcase image dimensions', () => {
  it('matches 3:4 portrait ratio (585x780) for all project cards', async () => {
    for (const name of cards) {
      const full = resolve('public/images/projects', name);
      expect(existsSync(full), `missing ${name}`).toBe(true);
      const { w, h } = await getDims(full);
      expect(Math.abs(w / h - 585 / 780)).toBeLessThan(0.01);
      expect(w).toBeGreaterThanOrEqual(585);
    }
  });

  it('matches 3:4 portrait ratio (585x780) for all hero skill & cert provider cards', async () => {
    for (const name of skillCards) {
      const full = resolve('public/images/skills', name);
      expect(existsSync(full), `missing ${name}`).toBe(true);
      const { w, h } = await getDims(full);
      expect(Math.abs(w / h - 585 / 780)).toBeLessThan(0.01);
      expect(w).toBeGreaterThanOrEqual(585);
    }
  });

  it('matches 672x431 wide banner ratio for hero-featured-wide.png', async () => {
    const full = resolve('public/images/projects/hero-featured-wide.png');
    expect(existsSync(full)).toBe(true);
    const { w, h } = await getDims(full);
    expect(Math.abs(w / h - 672 / 431)).toBeLessThan(0.02);
    expect(w).toBeGreaterThanOrEqual(672);
  });
});

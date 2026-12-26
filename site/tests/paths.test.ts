import { describe, it, expect } from 'vitest';
import { withBase } from '../src/lib/paths';

describe('withBase', () => {
  it('prefixes root-relative paths with GitHub Pages base', () => {
    expect(withBase('/journey', '/sanketp27/')).toBe('/sanketp27/journey');
    expect(withBase('images/projects/nischay.png', '/sanketp27')).toBe('/sanketp27/images/projects/nischay.png');
  });

  it('handles empty or root base without double slashes', () => {
    expect(withBase('/projects', '/')).toBe('/projects');
    expect(withBase('/projects/', '')).toBe('/projects/');
  });

  it('leaves external URLs untouched', () => {
    expect(withBase('https://github.com/sanketp27', '/sanketp27/')).toBe('https://github.com/sanketp27');
  });
});

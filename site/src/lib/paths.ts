export function withBase(path: string, base: string = import.meta.env?.BASE_URL ?? '/'): string {
  if (!path) return base || '/';
  if (/^(https?:|mailto:|tel:|#)/i.test(path)) {
    return path;
  }

  const normalizedBase = base.replace(/\/+$/, '');
  const normalizedPath = path.replace(/^\/+/, '');

  if (!normalizedBase) {
    return `/${normalizedPath}`;
  }

  return `${normalizedBase}/${normalizedPath}`;
}

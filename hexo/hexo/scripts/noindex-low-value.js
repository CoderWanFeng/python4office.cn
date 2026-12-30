'use strict';

/**
 * 给低价值页面自动注入 noindex meta 标签（和 noindex-thin-tags.js 配套）
 *
 * 处理三类页面：
 * 1. translate/ 下的机翻英文页：无 hreflang、内容与中文原文重复、slug 仍是中文。
 * 2. project-updates/ 下的自动「项目更新播报」短文：模板化内容，对搜索价值低。
 * 3. 文章数 < MIN_ARTICLES 的薄分类页：和 tag 页同一阈值（默认 3 篇）。
 *
 * 只注入 <meta name="robots" content="noindex,follow">，不改 URL；
 * 页面仍可访问，内链权重照常传递。noindex-thin-tags.js 的 after_generate
 * 之后读取实际 HTML，会把这些 URL 一并从 sitemap / baidusitemap 中排除。
 *
 * 关闭方式：HEXO_NOINDEX_LOW_VALUE=0
 * 调整分类阈值：HEXO_NOINDEX_MIN_ARTICLES（与 tag 共用，≥1 整数）
 */

const NOINDEX_META = '<meta name="robots" content="noindex,follow">';
const DEFAULT_MIN_ARTICLES = 3;
const LOW_VALUE_PREFIXES = ['translate/', 'project-updates/'];

function isEnabled() {
  return process.env.HEXO_NOINDEX_LOW_VALUE !== '0';
}

function getMinArticles() {
  const n = parseInt(process.env.HEXO_NOINDEX_MIN_ARTICLES, 10);
  return Number.isFinite(n) && n >= 1 ? n : DEFAULT_MIN_ARTICLES;
}

function injectNoindex(html) {
  if (/<meta\s+name=["']robots["']/i.test(html)) return html;
  return html.replace('</head>', NOINDEX_META + '</head>');
}

function normalizePath(path) {
  let p = String(path || '');
  try {
    p = decodeURIComponent(p);
  } catch (_) {
    /* 保留原值 */
  }
  return p.replace(/^\/+/, '');
}

// 分类 route 目录前缀，形如 categories/<...>/
function categoryDir(cat) {
  const p = normalizePath(cat.path);
  return p.endsWith('/') ? p : p + '/';
}

// 每次渲染时按需收集薄分类路径（categories 对象在 locals 中惰性可用）。
function thinCategoryPaths() {
  const result = new Set();
  const cats = hexo.locals.get('categories');
  if (!cats || !cats.length) return result;
  const threshold = getMinArticles();
  cats.forEach(function (cat) {
    if ((cat.length || 0) >= threshold) return;
    result.add(categoryDir(cat));
  });
  return result;
}

hexo.extend.filter.register('after_render:html', function (content, data) {
  if (!isEnabled() || !data || !data.path) return content;
  const path = normalizePath(data.path);

  if (LOW_VALUE_PREFIXES.some(prefix => path.startsWith(prefix))) {
    return injectNoindex(content);
  }

  // categories/<...>/(page/N/)?index.html
  if (path.startsWith('categories/')) {
    for (const catPath of thinCategoryPaths()) {
      if (path === catPath + 'index.html' || path.startsWith(catPath + 'page/')) {
        return injectNoindex(content);
      }
    }
  }
  return content;
}, 10);

hexo.extend.filter.register('after_generate', function () {
  if (!isEnabled()) return;
  try {
    const threshold = getMinArticles();
    const cats = hexo.locals.get('categories');
    let total = 0, thinned = 0;
    if (cats && cats.length) {
      cats.forEach(function (cat) {
        total++;
        if ((cat.length || 0) < threshold) thinned++;
      });
    }
    hexo.log.info(
      '[noindex-low-value] 机翻 translate/ 与 project-updates/ 全量 noindex；' +
      '薄分类 %d / %d 个（< %d 篇）将 noindex。',
      thinned, total, threshold
    );
  } catch (_) {
    /* 忽略 */
  }
});

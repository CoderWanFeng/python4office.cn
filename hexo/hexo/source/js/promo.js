/*
 * 全站推广脚本（4 种广告形式，B 端友好）
 *
 *   ① 顶部公告条      — 全站每页（× 关闭后 24h 重新出现，轻量样式，不影响 AdSense 审核）
 *   ⑥ 文中段落广告    — 长文（每 5 段一条，最多 2 条）
 *   ② 文末 CTA 卡片   — 文章/独立页底部
 *
 * 配套样式：/css/promo.css
 * 所有外链均带 rel="nofollow sponsored noopener"，符合 Google AdSense 政策
 */
(function () {
  'use strict';

  var PROMO = {
    // ① 顶部公告条 → Loomy（讯飞 AI 工作搭子，cakegrowth 返佣）
    topUrl: 'https://loomy.cgref.cn/s/j7n6gjje1g',
    topText: '🤖 免费用 AI，各种大模型都有<span class="promo-top-wide">：Kimi、DeepSeek、千问、GLM、小米 MiMo</span>…',
    topCta: '免费领 →',
    topStorageKey: 'promo_top_closed_at',
    topCloseDays: 1,

    // ⑥ 文中段落广告 → 知识星球
    inlineUrl: 'https://python4office.cn/wechat-group/',
    inlineEvery: 5,
    inlineMax: 1,
    inlineMinParas: 5,
    inlineVariants: [
      { icon: '🤖', text: '<strong>免费用 AI 大模型</strong>：我把薅过的免费方法都整理在这，帮你省订阅费。', btn: '免费加入 →' }
    ],

    // ② 文末 CTA → LibTV（视频创作工具，cakegrowth 返佣）
    footerUrl: 'https://libtv.cgref.cn/s/9omkl4jn4d',
    footerTitle: '想做视频号 / 抖音 / 小红书？',
    footerDesc: 'AI 帮你一键生成，不用学剪辑，免费试用 3 次。',
    footerBtn: '免费试用 →'
  };

  var REL_ATTR = 'nofollow sponsored noopener';

  // ===== 公共：判断是否列表页 =====
  function isListPage() {
    return !!document.querySelector(
      '#recent-posts, #archive-result, #category-list, #tag-page-name, #page'
    ) && !document.querySelector('#article-container .post-content');
  }

  // ===== ① 顶部公告条（× 关闭后 24h 重新出现） =====
  function shouldShowTopBar() {
    try {
      var closedAt = localStorage.getItem(PROMO.topStorageKey);
      if (!closedAt) return true;
      return (Date.now() - parseInt(closedAt, 10)) / 86400000 > PROMO.topCloseDays;
    } catch (e) { return true; }
  }

  // 公告条在窄屏会折成两行，body 下移距离按实测高度给，不依赖 CSS 写死的 padding-top
  function syncBodyOffset(bar) {
    if (!bar || bar.style.display === 'none') return;
    document.body.style.paddingTop = (bar.offsetHeight + 4) + 'px';
  }

  function renderTopBar() {
    if (document.querySelector('.promo-top-bar')) return;
    if (!shouldShowTopBar()) return;

    var bar = document.createElement('div');
    bar.className = 'promo-top-bar';
    bar.innerHTML =
      '<span class="promo-text">' + PROMO.topText + '</span>' +
      '<a class="promo-cta-link" href="' + PROMO.topUrl + '" target="_blank" rel="' + REL_ATTR + '">' + PROMO.topCta + '</a>' +
      '<button type="button" class="promo-close" aria-label="关闭推广，24小时后自动重新出现" title="关闭推广，24小时后自动重新出现">×</button>';
    document.body.insertBefore(bar, document.body.firstChild);
    document.body.classList.add('promo-top-active');
    bar.style.display = 'block';
    syncBodyOffset(bar);
    window.addEventListener('resize', function () { syncBodyOffset(bar); });

    bar.querySelector('.promo-close').addEventListener('click', function () {
      bar.style.display = 'none';
      document.body.classList.remove('promo-top-active');
      document.body.style.paddingTop = '';
      try { localStorage.setItem(PROMO.topStorageKey, Date.now().toString()); } catch (e) {}
    });
  }

  // ===== ⑥ 文中段落广告 =====
  function buildInlineAdNode(index) {
    var v = PROMO.inlineVariants[index % PROMO.inlineVariants.length];
    var box = document.createElement('div');
    box.className = 'promo-inline';
    box.innerHTML =
      '<span class="promo-inline-icon">' + v.icon + '</span>' +
      '<span class="promo-inline-text">' + v.text + '</span>' +
      '<a class="promo-inline-btn" href="' + PROMO.inlineUrl + '" target="_blank" rel="' + REL_ATTR + '">' + v.btn + '</a>';
    return box;
  }

  function renderInlineAds() {
    var article = document.querySelector('#article-container');
    if (!article || isListPage() || article.querySelector('.promo-inline')) return;

    var paras = Array.prototype.filter.call(
      article.children,
      function (el) { return el.tagName === 'P' && el.textContent.trim().length > 30; }
    );
    if (paras.length < PROMO.inlineMinParas) return;

    var inserted = 0;
    for (var i = PROMO.inlineEvery - 1; i < paras.length; i += PROMO.inlineEvery) {
      if (inserted >= PROMO.inlineMax) break;
      var anchor = paras[i];
      var next = anchor.nextElementSibling;
      if (next && /^H[1-3]$/.test(next.tagName)) continue;
      anchor.parentNode.insertBefore(buildInlineAdNode(inserted), anchor.nextSibling);
      inserted++;
    }
  }

  // ===== ② 文末 CTA 卡片 =====
  function renderFooterCta() {
    var article = document.querySelector('#article-container');
    if (!article || isListPage() || article.querySelector('.promo-footer-cta')) return;

    var cta = document.createElement('div');
    cta.className = 'promo-footer-cta';
    cta.innerHTML =
      '<h3 class="promo-title">' + PROMO.footerTitle + '</h3>' +
      '<p class="promo-desc">' + PROMO.footerDesc + '</p>' +
      '<a class="promo-btn" href="' + PROMO.footerUrl + '" target="_blank" rel="' + REL_ATTR + '">' + PROMO.footerBtn + '</a>';
    article.appendChild(cta);
  }

  // ===== 初始化 =====
  function init() {
    renderTopBar();
    renderInlineAds();
    renderFooterCta();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // pjax 切换：仅重新注入文章页内容（顶部条不重新注入）
  document.addEventListener('pjax:complete', function () {
    renderInlineAds();
    renderFooterCta();
  });
})();

function memberCard(member) {
  // ruleid: vygl.javascript.xss.html-in-template-literal
  return `<li class="member"><strong>${member.displayName}</strong> joined ${member.since}</li>`;
}

function showBanner(container, notice) {
  // ruleid: vygl.javascript.xss.html-in-template-literal
  container.innerHTML = `<p role="alert">${notice}</p>`;
}

function avatarTag(profile) {
  // ruleid: vygl.javascript.xss.html-in-template-literal
  const tag = `<img alt="avatar" src="${profile.photoUrl}">`;
  return tag;
}

function memberCardEscaped(member) {
  // todook: vygl.javascript.xss.html-in-template-literal
  return `<li class="member"><strong>${escapeHtml(member.displayName)}</strong></li>`;
}

function showBannerPurified(container, notice) {
  // todook: vygl.javascript.xss.html-in-template-literal
  container.innerHTML = `<p role="alert">${DOMPurify.sanitize(notice)}</p>`;
}

function plainMessages(member, total) {
  // ok: vygl.javascript.xss.html-in-template-literal
  const greeting = `Welcome back, ${member.displayName}!`;
  // ok: vygl.javascript.xss.html-in-template-literal
  const staticMarkup = `<footer><small>All rights reserved</small></footer>`;
  // ok: vygl.javascript.xss.html-in-template-literal
  const comparison = `${total} items, limit is < ${member.quota}`;
  return [greeting, staticMarkup, comparison];
}

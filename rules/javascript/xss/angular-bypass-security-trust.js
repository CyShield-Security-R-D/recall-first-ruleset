// Angular DomSanitizer bypass fixtures

// Simulated Angular service usage
class ProfileComponent {
  constructor(sanitizer, renderer, el) {
    this.sanitizer = sanitizer;
    this.renderer = renderer;
    this.el = el;
  }

  renderBio(userInput) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedHtml = this.sanitizer.bypassSecurityTrustHtml(userInput);
  }

  setScript(userScript) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedScript = this.sanitizer.bypassSecurityTrustScript(userScript);
  }

  applyStyle(userStyle) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedStyle = this.sanitizer.bypassSecurityTrustStyle(userStyle);
  }

  setLink(userUrl) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedUrl = this.sanitizer.bypassSecurityTrustUrl(userUrl);
  }

  setResource(userResourceUrl) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedResource = this.sanitizer.bypassSecurityTrustResourceUrl(userResourceUrl);
  }

  injectViaRenderer(content) {
    // ruleid: vygl.javascript.xss.angular-bypass-security-trust
    this.renderer.setProperty(this.el.nativeElement, 'innerHTML', content);
  }

  // SAFE: constant string
  renderStatic() {
    // ok: vygl.javascript.xss.angular-bypass-security-trust
    this.trustedHtml = this.sanitizer.bypassSecurityTrustHtml("<strong>static</strong>");
  }

  setStaticStyle() {
    // ok: vygl.javascript.xss.angular-bypass-security-trust
    this.renderer.setProperty(this.el.nativeElement, 'innerHTML', "<b>safe</b>");
  }
}

module.exports = ProfileComponent;

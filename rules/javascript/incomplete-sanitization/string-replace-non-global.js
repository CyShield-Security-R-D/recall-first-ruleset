function quoteForSql(nickname) {
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return "'" + nickname.replace("'", "''") + "'";
}

function toHtmlText(comment) {
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  const step1 = comment.replace("&", "&amp;");
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return step1.replace("<", "&lt;");
}

function shellArgument(fileLabel) {
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  const noTicks = fileLabel.replace("`", "");
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return noTicks.replace('"', '\\"');
}

function headerValue(subject) {
  // ruleid: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return subject.replace("\n", " ");
}

function quoteForSqlFully(nickname) {
  // ok: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return "'" + nickname.replace(/'/g, "''") + "'";
}

function toHtmlTextFully(comment) {
  // ok: vygl.javascript.incomplete-sanitization.string-replace-non-global
  return comment.replaceAll("&", "&amp;").replaceAll("<", "&lt;");
}

function displayHelpers(breadcrumb, company, greeting) {
  // todook: vygl.javascript.incomplete-sanitization.string-replace-non-global
  const trail = breadcrumb.replace("/", " > ");
  // todook: vygl.javascript.incomplete-sanitization.string-replace-non-global
  const spoken = company.replace("&", "and");
  // ok: vygl.javascript.incomplete-sanitization.string-replace-non-global
  const filled = greeting.replace("{first}", "");
  return [trail, spoken, filled];
}

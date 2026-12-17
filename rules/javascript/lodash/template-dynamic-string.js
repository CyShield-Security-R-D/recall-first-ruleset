const _ = require("lodash");

function renderFromVar(tplString, data) {
  // ruleid: vygl.javascript.lodash.template-dynamic-string
  const compiled = _.template(tplString);
  return compiled(data);
}

function renderConcat(prefix, data) {
  // ruleid: vygl.javascript.lodash.template-dynamic-string
  const compiled = _.template("<h1>" + prefix + "</h1><%= x %>");
  return compiled(data);
}

function renderLiteral(name, data) {
  // ruleid: vygl.javascript.lodash.template-dynamic-string
  const compiled = _.template(`<div>${name}</div><%= x %>`);
  return compiled(data);
}

const { template } = require("lodash");
function renderDestructured(tpl, data) {
  // ruleid: vygl.javascript.lodash.template-dynamic-string
  const compiled = template(tpl);
  return compiled(data);
}

function renderSafe(data) {
  // ok: vygl.javascript.lodash.template-dynamic-string
  const compiled = _.template("<span>Hello <%= name %></span>");
  return compiled(data);
}

const React = require("react");
const DOMPurify = require("dompurify");

// --- JSX form ---
function ProfileBad(props) {
  // ruleid: vygl.javascript.xss.react-dangerously-set-inner-html
  return <div dangerouslySetInnerHTML={{__html: props.bio}} />;
}

function GreetBad(props) {
  // ruleid: vygl.javascript.xss.react-dangerously-set-inner-html
  return <p dangerouslySetInnerHTML={{__html: props.name}} />;
}

// --- React.createElement form ---
function ArticleBad(props) {
  // ruleid: vygl.javascript.xss.react-dangerously-set-inner-html
  return React.createElement("article", { dangerouslySetInnerHTML: { __html: props.content } });
}

// --- SAFE: DOMPurify sanitized ---
function ProfileSafe(props) {
  // ok: vygl.javascript.xss.react-dangerously-set-inner-html
  return <div dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(props.bio)}} />;
}

// --- SAFE: constant string ---
function StaticHtml() {
  // ok: vygl.javascript.xss.react-dangerously-set-inner-html
  return <div dangerouslySetInnerHTML={{__html: "<strong>static</strong>"}} />;
}

// --- SAFE: compiled-in constant HTML from a module const (no props reach __html) ---
const COMPILED_MARKUP = "<strong>welcome</strong>";
function StaticFromConst() {
  // ok: vygl.javascript.xss.react-dangerously-set-inner-html
  return <div dangerouslySetInnerHTML={{__html: COMPILED_MARKUP}} />;
}

// --- SAFE: __html from a non-prop object (anchored $PROPS binds to the props param) ---
function ConfigCard(props) {
  const cfg = loadStaticConfig();
  // ok: vygl.javascript.xss.react-dangerously-set-inner-html
  return <div dangerouslySetInnerHTML={{__html: cfg.template}} />;
}

// --- SAFE: a two-parameter list callback is not an HTTP handler; `record.body`
// is a field of a domain object, not the request body ---
function renderRecords(records) {
  return records.map((record, index) => {
    // ok: vygl.javascript.xss.react-dangerously-set-inner-html
    return <li key={index} dangerouslySetInnerHTML={{__html: record.body}} />;
  });
}

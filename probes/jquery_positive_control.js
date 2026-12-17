const $ = require('jquery');
function render() {
  const userInput = location.hash;
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $('#a').html(userInput);
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $('#b').find('.x').html(userInput);
  // ruleid: vygl.javascript.xss.jquery-html-sink
  jQuery('#c').closest('div').append(userInput);
  var el = $('#d');
  // ruleid: vygl.javascript.xss.jquery-html-sink
  el.html(userInput);
}
class Widget {
  constructor() { this.$el = $('#root'); }
  paint() {
    // ruleid: vygl.javascript.xss.jquery-html-sink
    this.$el.html(location.search);
  }
}
function notJquery(list, node) {
  // ok: vygl.javascript.xss.jquery-html-sink
  list.append(location.hash);
  // ok: vygl.javascript.xss.jquery-html-sink
  node.after(document.referrer);
}
module.exports = { render, Widget, notJquery };

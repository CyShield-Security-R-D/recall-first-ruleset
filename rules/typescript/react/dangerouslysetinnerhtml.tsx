// License: MIT (c) GitLab Inc.

const App = () => {
  const data = 'lorem <b>ipsum</b>';

  // ruleid:vygl.typescript.react.dangerouslysetinnerhtml
  return (
    <div
      dangerouslySetInnerHTML={{__html: data}}
    />
  );
}

const App2 = () => {
  const data = 'lorem <b>ipsum</b>';

  // ok:vygl.typescript.react.dangerouslysetinnerhtml
  return (
    <div>
      {data}
    </div>
  );
}

export default App;

import DOMPurify from 'dompurify';

const AppSanitized = () => {
  const data = 'lorem <b>ipsum</b>';

  // ok:vygl.typescript.react.dangerouslysetinnerhtml
  return (
    <div
      dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(data)}}
    />
  );
}

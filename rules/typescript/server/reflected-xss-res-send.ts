import express, { Request, Response } from "express";
import he from "he";
import escapeHtml from "escape-html";
import DOMPurify from "dompurify";

const app = express();

app.get("/search", (req: Request, res: Response) => {
  const q = req.query.q;
  // ruleid: vygl.typescript.server.reflected-xss-res-send
  res.send(`<html><body>Results for: ${q}</body></html>`);
});

app.get("/hello/:name", (req: Request, res: Response) => {
  const name = req.params.name;
  // ruleid: vygl.typescript.server.reflected-xss-res-send
  res.write(`<h1>Hello ${name}</h1>`);
});

app.post("/echo", (req: Request, res: Response) => {
  const msg = req.body.message;
  // ruleid: vygl.typescript.server.reflected-xss-res-send
  res.end(msg);
});

app.get("/agent", async (req: Request, res: Response) => {
  const ua = req.headers["user-agent"];
  // ruleid: vygl.typescript.server.reflected-xss-res-send
  res.send(`<p>Agent: ${ua}</p>`);
});

app.post("/optional", async (req: Request, res: Response) => {
  const msg = req.body?.message ?? "";
  // ruleid: vygl.typescript.server.reflected-xss-res-send
  res.send(`<p>${msg}</p>`);
});

app.get("/safe-encode", (req: Request, res: Response) => {
  const q2 = req.query.q;
  // ok: vygl.typescript.server.reflected-xss-res-send
  res.send(he.encode(q2 as string));
});

app.get("/safe-escape/:name", (req: Request, res: Response) => {
  const n2 = req.params.name;
  // ok: vygl.typescript.server.reflected-xss-res-send
  res.send(escapeHtml(n2));
});

app.post("/safe-purify", (req: Request, res: Response) => {
  const body = req.body.html;
  // ok: vygl.typescript.server.reflected-xss-res-send
  res.send(DOMPurify.sanitize(body));
});

// Not request data: .get() on a non-request object inside a handler (the old
// unanchored $REQ.get(...) matched config.get, map.get, etc.).
app.get("/config", (req: Request, res: Response) => {
  const banner = config.get("app.banner");
  // ok: vygl.typescript.server.reflected-xss-res-send
  res.send(`<div>${banner}</div>`);
});

// Not a request handler: worker over a server-built job payload. The old
// unanchored rule treated job.query.x as request data.
export function renderJob(job: { query: { html: string }, res: Response }) {
  // ok: vygl.typescript.server.reflected-xss-res-send
  job.res.send(job.query.html);
}

declare const config: { get(key: string): string };

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[], sinks: any[]) {
  return comments.map((comment, out) => {
    // ok: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, out) => {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, out: Response) {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
}

export async function typedOtherLookalike(comment: ReviewComment, out: number) {
    // ok: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    res.write(`<li>${comment.body.text}</li>`);
}

export const nextNamedLookalike = async (comment, out, next) => {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
};

export const handlerTypedLookalike: RequestHandler = async (comment, out) => {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, out) => {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, out) => {
    // ok: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, out: number) {
    // ruleid: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
}

// ... but an outgoing `RequestOptions` object is not.
export async function requestOptionsLookalike(comment: RequestOptions, out: number) {
    // ok: vygl.typescript.server.reflected-xss-res-send
    out.write(`<li>${comment.body.text}</li>`);
}

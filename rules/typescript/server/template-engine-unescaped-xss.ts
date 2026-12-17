import express, { Request, Response } from "express";
import ejs from "ejs";
import Handlebars from "handlebars";
import nunjucks from "nunjucks";
import he from "he";

const app = express();

app.get("/greet", (req: Request, res: Response) => {
  const userInput = req.query.name;
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  ejs.render("<h1><%= title %></h1>", { title: userInput });
});

app.post("/bio", (req: Request, res: Response) => {
  const bio = req.body.bio;
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  new Handlebars.SafeString(bio);
});

app.get("/find", (req: Request, res: Response) => {
  const search = req.query.q;
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  nunjucks.renderString("<p>{{ term }}</p>", { term: search });
});

app.get("/page/:title", (req: Request, res: Response) => {
  const title = req.params.title;
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  res.render("page", { title: title });
});

app.post("/result", (req: Request, res: Response) => {
  // whole request body spread into the render context
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  res.render("result", { ...req.body });
});

app.post("/optional", (req: Request, res: Response) => {
  const note = req.body?.note;
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  res.render("note", { note: note });
});

app.post("/merged", (req: Request, res: Response) => {
  const themeVars = { bg: "dark" };
  // request body spread mixed with other spreads still reaches the context
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss
  res.render("merged", { ...req.body, ...themeVars });
});

app.get("/safe-encode", (req: Request, res: Response) => {
  const rawInput = req.query.name;
  // ok: vygl.typescript.server.template-engine-unescaped-xss
  ejs.render("<h1><%= title %></h1>", { title: he.encode(rawInput as string) });
});

app.get("/safe-uri", (req: Request, res: Response) => {
  const next = req.query.next;
  // ok: vygl.typescript.server.template-engine-unescaped-xss
  res.render("redirect", { next: encodeURIComponent(next as string) });
});

// Not request data: .get() on a non-request object inside a handler (the old
// unanchored $REQ.get(...) matched settings.get, map.get, etc.).
app.get("/title", (req: Request, res: Response) => {
  const title = settings.get("site.title");
  // ok: vygl.typescript.server.template-engine-unescaped-xss
  res.render("page", { title: title });
});

declare const settings: { get(key: string): string };

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const userInput = comment.query.name;
    // ok: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const userInput = comment.query.name;
    // ok: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}

export const nextNamedLookalike = async (comment, index, next) => {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const userInput = comment.query.name;
    // ok: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}

export const nextSecondLookalike = async (comment, next) => {
    const userInput = comment.query.name;
    // ruleid: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const userInput = comment.query.name;
    // ok: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
}

export const errNextLookalike = async (err, next) => {
    const userInput = err.query.name;
    // ok: vygl.typescript.server.template-engine-unescaped-xss
    ejs.render("<h1><%= title %></h1>", { title: userInput });
};

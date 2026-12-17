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

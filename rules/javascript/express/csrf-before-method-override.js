const express = require('express');

function buildStorefront() {
  const shop = express();
  shop.use(express.cookieParser());
  // ruleid: vygl.javascript.express.csrf-before-method-override
  shop.use(express.csrf());
  shop.use(express.methodOverride());
  return shop;
}

function buildBackOffice(mw) {
  const admin = express();
  // ruleid: vygl.javascript.express.csrf-before-method-override
  admin.use(mw.csrf());
  admin.use(express.json());
  admin.use(mw.methodOverride());
  return admin;
}

function buildStorefrontOrdered() {
  const shop = express();
  // ok: vygl.javascript.express.csrf-before-method-override
  shop.use(express.methodOverride());
  shop.use(express.cookieParser());
  // ok: vygl.javascript.express.csrf-before-method-override
  shop.use(express.csrf());
  return shop;
}

function buildReadOnlyApi() {
  const feed = express();
  // ok: vygl.javascript.express.csrf-before-method-override
  feed.use(express.csrf());
  feed.use(express.json());
  return feed;
}

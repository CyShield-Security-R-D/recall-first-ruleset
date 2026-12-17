const express = require("express");
const { graphqlUploadExpress } = require("graphql-upload");

const app = express();

// ruleid: vygl.javascript.graphql.upload-no-limits
app.use(graphqlUploadExpress());

// ruleid: vygl.javascript.graphql.upload-no-limits
app.use(graphqlUploadExpress({}));

// ok: vygl.javascript.graphql.upload-no-limits
app.use(graphqlUploadExpress({ maxFileSize: 10000000, maxFiles: 5 }));

module.exports = app;

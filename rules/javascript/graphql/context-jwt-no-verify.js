const jwt = require("jsonwebtoken");
const { ApolloServer } = require("@apollo/server");

const SECRET = process.env.JWT_SECRET;

const server = new ApolloServer({
  typeDefs: require("./schema"),
  resolvers: require("./resolvers"),
});

const insecureContext = async ({ req }) => {
  const token = (req.headers.authorization || "").replace("Bearer ", "");
  // ruleid: vygl.javascript.graphql.context-jwt-no-verify
  const user = jwt.decode(token);
  return { user };
};

const noneAlgContext = async ({ req }) => {
  const token = (req.headers.authorization || "").replace("Bearer ", "");
  // ruleid: vygl.javascript.graphql.context-jwt-no-verify
  const user = jwt.verify(token, SECRET, { algorithms: ["none"] });
  return { user };
};

const safeContext = async ({ req }) => {
  const token = (req.headers.authorization || "").replace("Bearer ", "");
  // ok: vygl.javascript.graphql.context-jwt-no-verify
  const user = jwt.verify(token, SECRET, { algorithms: ["RS256"] });
  return { user };
};

module.exports = { server, insecureContext, noneAlgContext, safeContext };

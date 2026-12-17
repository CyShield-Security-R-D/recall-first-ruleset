const { ApolloServer } = require("@apollo/server");
const {
  ApolloServerPluginLandingPageGraphQLPlayground,
  ApolloServerPluginLandingPageProductionDefault,
} = require("@apollo/server/plugin/landingPage/default");
const typeDefs = require("./schema");
const resolvers = require("./resolvers");

// ruleid: vygl.javascript.graphql.playground-enabled
const server = new ApolloServer({
  typeDefs,
  resolvers,
  playground: true,
});

const withPlugin = new ApolloServer({
  typeDefs,
  resolvers,
  plugins: [
    // ruleid: vygl.javascript.graphql.playground-enabled
    ApolloServerPluginLandingPageGraphQLPlayground(),
  ],
});

const safe = new ApolloServer({
  typeDefs,
  resolvers,
  plugins: [
    // ok: vygl.javascript.graphql.playground-enabled
    ApolloServerPluginLandingPageProductionDefault(),
  ],
});

module.exports = { server, withPlugin, safe };

package handlers

import (
	"context"
	"strconv"

	"github.com/gofiber/fiber/v2"
	"go.mongodb.org/mongo-driver/bson"
	"go.mongodb.org/mongo-driver/mongo"
)

var users *mongo.Collection

func findUser(c *fiber.Ctx) error {
	name := c.Query("name")
	// ruleid: vygl.go.fiber.nosql-injection
	res := users.FindOne(c.Context(), bson.M{"name": name})
	_ = res
	return nil
}

func loginRaw(c *fiber.Ctx) error {
	var creds bson.M
	if err := c.BodyParser(&creds); err != nil {
		return err
	}
	body := c.Body()
	// ruleid: vygl.go.fiber.nosql-injection
	res := users.FindOne(c.Context(), bson.M{"token": body})
	_ = res
	return nil
}

func deleteUser(c *fiber.Ctx) error {
	id := c.Params("id")
	// ruleid: vygl.go.fiber.nosql-injection
	_, err := users.DeleteOne(c.Context(), bson.M{"_id": id})
	return err
}

func findUserSafe(c *fiber.Ctx) error {
	name := c.Query("name")
	filter := bson.M{"name": "fixed"}
	_ = name
	// ok: vygl.go.fiber.nosql-injection
	res := users.FindOne(c.Context(), filter)
	_ = res
	return nil
}

func findUserByAge(c *fiber.Ctx) error {
	age, _ := strconv.Atoi(c.Query("age"))
	// ok: vygl.go.fiber.nosql-injection
	res := users.FindOne(c.Context(), bson.M{"age": age})
	_ = res
	return nil
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type cacheStore struct{}

func (s *cacheStore) Query(k string) string { return k }

func drainCache(s *cacheStore) {
	v := s.Query("name")
	// ok: vygl.go.fiber.nosql-injection
	res := users.FindOne(context.TODO(), bson.M{"name": v})
	_ = res
}

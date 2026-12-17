package rpcdispatch

import (
	"net/http"
	"reflect"
)

type ledgerService struct {
	Balance int64
	apiKey  string
}

func (l *ledgerService) Ping() string { return "pong" }

func invoke(w http.ResponseWriter, r *http.Request, svc *ledgerService) {
	action := r.URL.Query().Get("action")
	// ruleid: vygl.go.reflection.unsafe-reflect-by-name
	target := reflect.ValueOf(svc).MethodByName(action)
	if target.IsValid() {
		target.Call(nil)
	}
}

func readColumn(svc *ledgerService, column string) interface{} {
	record := reflect.ValueOf(svc).Elem()
	// ruleid: vygl.go.reflection.unsafe-reflect-by-name
	return record.FieldByName(column).Interface()
}

func health(svc *ledgerService) string {
	// ok: vygl.go.reflection.unsafe-reflect-by-name
	probe := reflect.ValueOf(svc).MethodByName("Ping")
	return probe.Call(nil)[0].String()
}

func currentBalance(svc *ledgerService) int64 {
	record := reflect.Indirect(reflect.ValueOf(svc))
	// ok: vygl.go.reflection.unsafe-reflect-by-name
	return record.FieldByName("Balance").Int()
}

func invokeAllowed(svc *ledgerService, action string) string {
	switch action {
	case "ping":
		// ok: vygl.go.reflection.unsafe-reflect-by-name
		return svc.Ping()
	}
	return ""
}

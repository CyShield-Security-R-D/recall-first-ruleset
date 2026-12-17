package upstream

import (
	"net/http"
	"net/url"
)

// Parsed once at start-up and read by every handler.
var billingAPI, _ = url.Parse("https://billing.internal.example/v2")

func invoiceLookup(w http.ResponseWriter, r *http.Request) {
	dest := billingAPI
	// ruleid: vygl.go.net-http.shared-url-struct-mutation
	dest.RawQuery = "invoice=" + url.QueryEscape(r.FormValue("invoice"))
	http.Redirect(w, r, dest.String(), http.StatusFound)
}

func customerLookup(w http.ResponseWriter, r *http.Request) {
	dest := billingAPI
	// ruleid: vygl.go.net-http.shared-url-struct-mutation
	dest.Path = "/v2/customers/" + r.PathValue("id")
	// ruleid: vygl.go.net-http.shared-url-struct-mutation
	dest.Fragment = "summary"
	http.Redirect(w, r, dest.String(), http.StatusFound)
}

func refundLookup(w http.ResponseWriter, r *http.Request) {
	fresh, err := url.Parse("https://billing.internal.example/v2/refunds")
	if err != nil {
		http.Error(w, "config error", http.StatusInternalServerError)
		return
	}
	dest := fresh
	// ok: vygl.go.net-http.shared-url-struct-mutation
	dest.RawQuery = "ref=" + url.QueryEscape(r.FormValue("ref"))
	http.Redirect(w, r, dest.String(), http.StatusFound)
}

func statementLookup(w http.ResponseWriter, r *http.Request) {
	dest := &url.URL{Scheme: "https", Host: "billing.internal.example"}
	// ok: vygl.go.net-http.shared-url-struct-mutation
	dest.Path = "/v2/statements/" + r.PathValue("month")
	http.Redirect(w, r, dest.String(), http.StatusFound)
}

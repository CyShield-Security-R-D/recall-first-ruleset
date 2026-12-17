package webshop

import (
	"net/http"

	sessions "github.com/gorilla/sessions"
)

var cartStore = sessions.NewCookieStore([]byte("placeholder"))

func rememberCart(w http.ResponseWriter, r *http.Request) {
	basket, _ := cartStore.Get(r, "cart")
	// ruleid: vygl.go.gorilla.session-cookie-missing-secure
	basket.Options = &sessions.Options{
		Path:     "/cart",
		MaxAge:   1800,
		HttpOnly: true,
	}
	basket.Save(r, w)
}

func rememberWishlist(w http.ResponseWriter, r *http.Request) {
	basket, _ := cartStore.Get(r, "wishlist")
	// ruleid: vygl.go.gorilla.session-cookie-missing-secure
	basket.Options = &sessions.Options{Path: "/wishlist", Secure: false, HttpOnly: true}
	basket.Save(r, w)
}

func rememberCheckout(w http.ResponseWriter, r *http.Request) {
	basket, _ := cartStore.Get(r, "checkout")
	// ok: vygl.go.gorilla.session-cookie-missing-secure
	basket.Options = &sessions.Options{
		Path:     "/checkout",
		MaxAge:   600,
		Secure:   true,
		HttpOnly: true,
	}
	basket.Save(r, w)
}

func configureStore() {
	// ok: vygl.go.gorilla.session-cookie-missing-secure
	cartStore.Options = &sessions.Options{Secure: true, Path: "/"}
	// ok: vygl.go.gorilla.session-cookie-missing-secure
	http.SetCookie(nil, &http.Cookie{Name: "theme", Value: "dark"})
}

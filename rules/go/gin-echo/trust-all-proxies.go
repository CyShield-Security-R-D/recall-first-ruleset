package handlers

import (
	"github.com/gin-gonic/gin"
)

func setupTrustAll() *gin.Engine {
	r := gin.Default()
	// ruleid: vygl.go.gin-echo.trust-all-proxies
	r.SetTrustedProxies([]string{"0.0.0.0/0"})
	return r
}

func setupTrustAllV6() *gin.Engine {
	r := gin.Default()
	// ruleid: vygl.go.gin-echo.trust-all-proxies
	r.SetTrustedProxies([]string{"::/0"})
	return r
}

func setupTrustLB() *gin.Engine {
	r := gin.Default()
	// ok: vygl.go.gin-echo.trust-all-proxies
	r.SetTrustedProxies([]string{"10.0.0.0/8"})
	return r
}

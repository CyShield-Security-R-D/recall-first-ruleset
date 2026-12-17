package handlers

import (
	"net/http"

	"github.com/gin-gonic/gin"
)

func registerStaticBad(r *gin.Engine) {
	// ruleid: vygl.go.gin-echo.static-root-exposure
	r.Static("/files", "/")
}

func registerStaticDot(r *gin.Engine) {
	// ruleid: vygl.go.gin-echo.static-root-exposure
	r.Static("/assets", ".")
}

func registerStaticFSRoot(r *gin.Engine) {
	// ruleid: vygl.go.gin-echo.static-root-exposure
	r.StaticFS("/files", http.Dir("/"))
}

func registerStaticGood(r *gin.Engine) {
	// ok: vygl.go.gin-echo.static-root-exposure
	r.Static("/assets", "./public")
}

package rulesengine

import (
	"fmt"
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/robertkrimen/otto"
)

// Discount formula arrives straight from the browser.
func previewDiscount(w http.ResponseWriter, req *http.Request) {
	formula := req.FormValue("formula")
	engine := otto.New()
	// ruleid: vygl.go.code-injection.otto-vm-run-tainted
	result, _ := engine.Run("var total = " + formula)
	fmt.Fprintln(w, result)
}

func evalWidgetFilter(ctx *gin.Context) {
	predicate := ctx.Query("where")
	var interp *otto.Otto
	interp = otto.New()
	// ruleid: vygl.go.code-injection.otto-vm-run-tainted
	out, _ := interp.Eval(predicate)
	ctx.JSON(200, out)
}

func compileHeaderSnippet(w http.ResponseWriter, req *http.Request) {
	js := otto.New()
	// ruleid: vygl.go.code-injection.otto-vm-run-tainted
	_, err := js.Compile("hook.js", req.Header.Get("X-Hook-Body"))
	fmt.Fprintln(w, err)
}

// The user value is bound as data; the program text is fixed.
func scoreWithBoundInput(w http.ResponseWriter, req *http.Request) {
	engine := otto.New()
	engine.Set("weight", req.FormValue("weight"))
	// ok: vygl.go.code-injection.otto-vm-run-tainted
	result, _ := engine.Run("Number(weight) * 1.2")
	fmt.Fprintln(w, result)
}

// Numeric conversion strips anything that is not an integer.
func repeatBanner(w http.ResponseWriter, req *http.Request) {
	times, err := strconv.Atoi(req.URL.Query().Get("times"))
	if err != nil {
		http.Error(w, "bad count", http.StatusBadRequest)
		return
	}
	engine := otto.New()
	// ok: vygl.go.code-injection.otto-vm-run-tainted
	result, _ := engine.Run(fmt.Sprintf("new Array(%d).join('=')", times))
	fmt.Fprintln(w, result)
}

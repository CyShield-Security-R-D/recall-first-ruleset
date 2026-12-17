package com.example.config;

import org.apache.struts2.interceptor.parameter.ParametersInterceptor;

public class InterceptorConfig {

    public void widenAccept(ParametersInterceptor interceptor) {
        // ruleid: vygl.java.struts.parametersinterceptor-accept-all
        interceptor.setAcceptParamNames(".*");
    }

    public void clearExclude(ParametersInterceptor interceptor) {
        // ruleid: vygl.java.struts.parametersinterceptor-accept-all
        interceptor.setExcludeParams("");
    }

    public void restrictiveAccept(ParametersInterceptor interceptor) {
        // ok: vygl.java.struts.parametersinterceptor-accept-all
        interceptor.setAcceptParamNames("[a-zA-Z0-9._]+");
    }
}

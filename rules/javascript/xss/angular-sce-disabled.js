const IS_KIOSK_BUILD = window.__BUILD__ === 'kiosk';

angular.module('helpdesk', ['ngSanitize'])
  .config(function ($sceProvider, $locationProvider) {
    // ruleid: vygl.javascript.xss.angular-sce-disabled
    const wasStrict = $sceProvider.enabled(false);
    $locationProvider.html5Mode(wasStrict);
  })
  .run(['$sce', '$log', function ($sce, $log) {
    // ruleid: vygl.javascript.xss.angular-sce-disabled
    $log.warn('strict escaping now', $sce.enabled(false));
  }]);

angular.module('helpdesk.widgets', [])
  .config(['$sceProvider', '$compileProvider', function (sceCfg, compileCfg) {
    // ruleid: vygl.javascript.xss.angular-sce-disabled
    sceCfg.enabled(false);
    // ok: vygl.javascript.xss.angular-sce-disabled
    compileCfg.debugInfoEnabled(false);
  }]);

angular.module('helpdesk.secure', [])
  .config(function ($sceProvider, $animateProvider) {
    // ok: vygl.javascript.xss.angular-sce-disabled
    const stillStrict = $sceProvider.enabled(true);
    // ok: vygl.javascript.xss.angular-sce-disabled
    $animateProvider.enabled(false);
    // ok: vygl.javascript.xss.angular-sce-disabled
    $sceProvider.enabled(!IS_KIOSK_BUILD || stillStrict);
  })
  .controller('TicketCtrl', function ($scope, $sce) {
    // ok: vygl.javascript.xss.angular-sce-disabled
    $scope.strict = $sce.isEnabled();
    $scope.body = $sce.trustAsHtml(DOMPurify.sanitize($scope.ticket.html));
  });

package filters

import javax.inject._
import play.api.http.HttpFilters
import play.api.mvc.EssentialFilter
import play.filters.csrf.CSRFFilter
import play.filters.headers.SecurityHeadersFilter
import play.filters.gzip.GzipFilter

// ruleid: vygl.scala.play.disabled-security-filters
class Filters @Inject() (gzip: GzipFilter) extends HttpFilters {
  override val filters: Seq[EssentialFilter] = Seq(gzip)
}

// ok: vygl.scala.play.disabled-security-filters
class SecureFilters @Inject() (
    csrf: CSRFFilter,
    headers: SecurityHeadersFilter,
    gzip: GzipFilter
) extends HttpFilters {
  override val filters: Seq[EssentialFilter] = Seq(csrf, headers, gzip)
}

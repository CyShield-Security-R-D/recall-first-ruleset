import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import org.springframework.web.client.RestTemplate
import org.springframework.web.reactive.function.client.WebClient

@RestController
class ProxyController(
    private val restTemplate: RestTemplate,
    private val webClient: WebClient,
) {
    @GetMapping("/fetch")
    fun fetch(@RequestParam url: String): String {
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        return restTemplate.getForObject(url, String::class.java) ?: ""
    }

    @GetMapping("/exchange")
    fun exchange(@RequestParam target: String): String {
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        val resp = restTemplate.getForEntity(target, String::class.java)
        return resp.body ?: ""
    }

    @GetMapping("/webclient")
    fun webclient(@RequestParam u: String): String {
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        return webClient.get().uri(u).retrieve().bodyToMono(String::class.java).block() ?: ""
    }

    @GetMapping("/safe")
    fun safe(): String {
        // ok: vygl.kotlin.spring.ssrf-resttemplate-webclient
        return restTemplate.getForObject("https://api.internal/health", String::class.java) ?: ""
    }

    // put / delete on a map or repository are not outbound HTTP requests.
    @GetMapping("/not-http")
    fun notHttp(@RequestParam key: String): String {
        val seen = HashMap<String, String>()
        // ok: vygl.kotlin.spring.ssrf-resttemplate-webclient
        seen.put(key, "1")
        // ok: vygl.kotlin.spring.ssrf-resttemplate-webclient
        userRepository.delete(key)
        return "ok"
    }

    @GetMapping("/purge")
    fun purge(@RequestParam url: String): String {
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        restTemplate.delete(url)
        return "ok"
    }

    // A RestTemplate passed in under an uninformative name is bound by its declared type.
    fun purgeWith(@RequestParam url: String, rt: RestTemplate): String {
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        rt.delete(url)
        return "ok"
    }

    // A RestTemplate constructed locally under an uninformative name is bound by its construction.
    @GetMapping("/purge-local")
    fun purgeLocal(@RequestParam url: String): String {
        val r = RestTemplate()
        // ruleid: vygl.kotlin.spring.ssrf-resttemplate-webclient
        r.delete(url)
        val seen = HashMap<String, Int>()
        // ok: vygl.kotlin.spring.ssrf-resttemplate-webclient
        seen.put(url, 1)
        return "ok"
    }
}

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
}

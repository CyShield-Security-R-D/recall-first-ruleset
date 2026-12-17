<?php

class PricingFormula
{
    private string $expression;

    public function __construct(string $expression)
    {
        $this->expression = $expression;
    }

    public function compute(float $base): float
    {
        // ruleid: vygl.php.code-injection.eval-dynamic-argument
        eval('$total = ' . $this->expression . ';');
        return $total;
    }

    public function runHook(array $plugin): void
    {
        // ruleid: vygl.php.code-injection.eval-dynamic-argument
        eval($plugin['on_checkout']);
    }

    public function interpolated(string $discountCode): void
    {
        // ruleid: vygl.php.code-injection.eval-dynamic-argument
        eval("apply_discount('{$discountCode}');");
    }

    public function warmCache(): void
    {
        // ok: vygl.php.code-injection.eval-dynamic-argument
        eval('$GLOBALS["pricing_cache_ready"] = true;');
    }

    public function legacyShim(): void
    {
        // ok: vygl.php.code-injection.eval-dynamic-argument
        eval("if (!function_exists('money_fmt')) { function money_fmt(\$v) { return number_format(\$v, 2); } }");
    }

    public function safeCompute(float $base, float $rate): float
    {
        // ok: vygl.php.code-injection.eval-dynamic-argument
        return round($base * (1 + $rate), 2);
    }
}

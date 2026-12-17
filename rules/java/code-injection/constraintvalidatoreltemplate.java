package shop.validation;

import javax.validation.ConstraintValidator;
import javax.validation.ConstraintValidatorContext;
import org.owasp.encoder.Encode;

public class CouponCodeValidator implements ConstraintValidator<CouponCode, String> {

    @Override
    public boolean isValid(String coupon, ConstraintValidatorContext ctx) {
        if (coupon != null && coupon.matches("[A-Z0-9]{8}")) {
            return true;
        }
        ctx.disableDefaultConstraintViolation();
        // ruleid: vygl.java.code-injection.constraintvalidatoreltemplate
        ctx.buildConstraintViolationWithTemplate("Unknown coupon " + coupon).addConstraintViolation();
        return false;
    }

    boolean rejectWithBuilder(CharSequence nickname, ConstraintValidatorContext ctx) {
        StringBuilder text = new StringBuilder("Nickname rejected: ");
        text.append(nickname);
        // ruleid: vygl.java.code-injection.constraintvalidatoreltemplate
        ctx.buildConstraintViolationWithTemplate(text.toString()).addConstraintViolation();
        return false;
    }

    boolean rejectWithStaticKey(String coupon, ConstraintValidatorContext ctx) {
        ctx.disableDefaultConstraintViolation();
        // ok: vygl.java.code-injection.constraintvalidatoreltemplate
        ctx.buildConstraintViolationWithTemplate("{shop.coupon.unknown}").addConstraintViolation();
        return false;
    }

    boolean rejectEncoded(String coupon, ConstraintValidatorContext ctx) {
        String shown = Encode.forJava(coupon);
        // ok: vygl.java.code-injection.constraintvalidatoreltemplate
        ctx.buildConstraintViolationWithTemplate("Unknown coupon " + shown).addConstraintViolation();
        return false;
    }

    boolean rejectWithCounter(int attempts, ConstraintValidatorContext ctx) {
        String summary = "Too many attempts: " + attempts;
        // ok: vygl.java.code-injection.constraintvalidatoreltemplate
        ctx.buildConstraintViolationWithTemplate(summary).addConstraintViolation();
        return false;
    }
}

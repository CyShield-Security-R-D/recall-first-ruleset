package booking.tokens;

import io.jsonwebtoken.*;
import java.security.Key;
import java.util.Date;

public class ReservationTokenIssuer {

    private final Key signingKey;

    ReservationTokenIssuer(Key signingKey) {
        this.signingKey = signingKey;
    }

    String unsignedVoucher(String guestId) {
        // ruleid: vygl.java.crypto.jjwtnonealgorithm
        return Jwts.builder().setSubject(guestId).setIssuedAt(new Date()).compact();
    }

    String bareVoucher() {
        // ruleid: vygl.java.crypto.jjwtnonealgorithm
        String voucher = Jwts.builder().compact();
        return voucher;
    }

    String noneVoucher(JwtBuilder draft) {
        // ruleid: vygl.java.crypto.jjwtnonealgorithm
        draft.signWith(signingKey, SignatureAlgorithm.NONE);
        return draft.toString();
    }

    String signedVoucher(String guestId) {
        // ok: vygl.java.crypto.jjwtnonealgorithm
        return Jwts.builder().setSubject(guestId).signWith(signingKey).compact();
    }

    String signedWithAlgorithm(String guestId, Date until) {
        // ok: vygl.java.crypto.jjwtnonealgorithm
        return Jwts.builder().setSubject(guestId).signWith(signingKey, SignatureAlgorithm.HS512).setExpiration(until).compact();
    }

    Claims readVoucher(String voucher) {
        // ok: vygl.java.crypto.jjwtnonealgorithm
        return Jwts.parserBuilder().setSigningKey(signingKey).build().parseClaimsJws(voucher).getBody();
    }
}

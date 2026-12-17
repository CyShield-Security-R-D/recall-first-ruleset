package fixtures.profiles;

import java.text.Normalizer;
import java.util.regex.Pattern;

public class DisplayNameFilter {

    // Fullwidth brackets pass the check and only turn into < > during normalisation.
    public String checkThenNormalize(String displayName) {
        // ruleid: vygl.java.strings.normalizeaftervalidation
        Pattern brackets = Pattern.compile("[<>]");
        brackets.matcher(displayName);
        Normalizer.normalize(displayName, Normalizer.Form.NFKC);
        return displayName;
    }

    public boolean looksClean(String nickname) {
        // ruleid: vygl.java.strings.normalizeaftervalidation
        Pattern brackets = Pattern.compile("[<>]");
        brackets.matcher(nickname);
        int before = nickname.length();
        Normalizer.normalize(nickname, Normalizer.Form.NFKD);
        return before > 0;
    }

    // Canonical form first, validation on the canonical form.
    public String normalizeThenCheck(String displayName) {
        // ok: vygl.java.strings.normalizeaftervalidation
        String canonical = Normalizer.normalize(displayName, Normalizer.Form.NFKC);
        Pattern brackets = Pattern.compile("[<>]");
        brackets.matcher(canonical);
        return canonical;
    }

    // Validation without any later normalisation step.
    public boolean checkOnly(String nickname) {
        // ok: vygl.java.strings.normalizeaftervalidation
        Pattern brackets = Pattern.compile("[<>]");
        brackets.matcher(nickname);
        return !nickname.isEmpty();
    }
}

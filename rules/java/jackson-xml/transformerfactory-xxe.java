import java.io.InputStream;
import java.io.Reader;
import java.io.StringWriter;
import javax.xml.XMLConstants;
import javax.xml.transform.Templates;
import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerException;
import javax.xml.transform.TransformerFactory;
import javax.xml.transform.dom.DOMSource;
import javax.xml.transform.stream.StreamResult;
import javax.xml.transform.stream.StreamSource;
import org.w3c.dom.Document;

// Invoice rendering for a small wholesale shop: customers can upload their own invoice
// layouts (XSLT) and the shop turns order XML into HTML with them.
public class InvoiceLayoutRenderer {

    public String renderWithCustomerLayout(InputStream orderXml, InputStream layoutXsl)
            throws TransformerException {
        TransformerFactory layouts = TransformerFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.transformerfactory-xxe
        Transformer page = layouts.newTransformer(new StreamSource(layoutXsl));
        StringWriter html = new StringWriter();
        page.transform(new StreamSource(orderXml), new StreamResult(html));
        return html.toString();
    }

    public Templates precompileTheme(Reader themeSheet) throws TransformerException {
        TransformerFactory themes = TransformerFactory.newDefaultInstance();
        // Closing only xsl:import / document() still leaves external DTDs open.
        themes.setAttribute(XMLConstants.ACCESS_EXTERNAL_STYLESHEET, "");
        // todoruleid: vygl.java.jackson-xml.transformerfactory-xxe
        return themes.newTemplates(new StreamSource(themeSheet));
    }

    public Transformer saxonLayout(StreamSource layout) throws TransformerException {
        TransformerFactory saxon = new net.sf.saxon.TransformerFactoryImpl();
        // todoruleid: vygl.java.jackson-xml.transformerfactory-xxe
        return saxon.newTransformer(layout);
    }

    public void previewOnce(StreamSource layout, StreamSource order, StreamResult target)
            throws TransformerException {
        // todoruleid: vygl.java.jackson-xml.transformerfactory-xxe
        TransformerFactory.newInstance().newTransformer(layout).transform(order, target);
    }

    public String renderLockedDown(InputStream orderXml, InputStream layoutXsl)
            throws TransformerException {
        TransformerFactory guarded = TransformerFactory.newInstance();
        guarded.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        guarded.setAttribute(XMLConstants.ACCESS_EXTERNAL_STYLESHEET, "");
        // ok: vygl.java.jackson-xml.transformerfactory-xxe
        Transformer page = guarded.newTransformer(new StreamSource(layoutXsl));
        StringWriter html = new StringWriter();
        page.transform(new StreamSource(orderXml), new StreamResult(html));
        return html.toString();
    }

    public Templates precompileSecure(Reader themeSheet) throws TransformerException {
        TransformerFactory secure = TransformerFactory.newInstance();
        secure.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
        // ok: vygl.java.jackson-xml.transformerfactory-xxe
        return secure.newTemplates(new StreamSource(themeSheet));
    }

    public String serialiseOrder(Document builtInMemory) throws TransformerException {
        StringWriter out = new StringWriter();
        // ok: vygl.java.jackson-xml.transformerfactory-xxe
        TransformerFactory.newInstance().newTransformer().transform(new DOMSource(builtInMemory), new StreamResult(out));
        return out.toString();
    }

    // The chained identity transformer is skipped on purpose, but fed an uploaded stream it
    // still parses that stream with external DTDs enabled.
    public String normaliseUpload(InputStream uploadedOrder) throws TransformerException {
        StringWriter out = new StringWriter();
        // todoruleid: vygl.java.jackson-xml.transformerfactory-xxe
        TransformerFactory.newInstance().newTransformer().transform(new StreamSource(uploadedOrder), new StreamResult(out));
        return out.toString();
    }

    // Any value for ACCESS_EXTERNAL_DTD counts as hardening, including "all".
    public Transformer reopenedFactory(StreamSource layout) throws TransformerException {
        TransformerFactory relaxed = TransformerFactory.newInstance();
        relaxed.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "all");
        // todoruleid: vygl.java.jackson-xml.transformerfactory-xxe
        return relaxed.newTransformer(layout);
    }

    // The same hardening spelled with the property URI strings is not recognised.
    public Transformer hardenedByPropertyName(StreamSource layout) throws TransformerException {
        TransformerFactory named = TransformerFactory.newInstance();
        named.setAttribute("http://javax.xml.XMLConstants/property/accessExternalDTD", "");
        named.setAttribute("http://javax.xml.XMLConstants/property/accessExternalStylesheet", "");
        // todook: vygl.java.jackson-xml.transformerfactory-xxe
        return named.newTransformer(layout);
    }
}

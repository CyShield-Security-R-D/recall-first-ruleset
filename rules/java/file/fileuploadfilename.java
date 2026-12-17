package claims.intake;

import java.util.ArrayList;
import java.util.List;
import org.apache.commons.fileupload.FileItem;
import org.apache.commons.fileupload.servlet.ServletFileUpload;

public class ReceiptUploadHandler {

    List<String> receiptNames(ServletFileUpload parser, javax.servlet.http.HttpServletRequest claimRequest) throws Exception {
        List<String> names = new ArrayList<>();
        List<FileItem> receipts = parser.parseRequest(claimRequest);
        for (FileItem receipt : receipts) {
            if (!receipt.isFormField()) {
                // ruleid: vygl.java.file.fileuploadfilename
                names.add(receipt.getName());
            }
        }
        return names;
    }

    String scanName(javax.servlet.http.Part scan) {
        // ruleid: vygl.java.file.fileuploadfilename
        String claimed = scan.getSubmittedFileName();
        return claimed;
    }

    String photoName(jakarta.servlet.http.Part photo) {
        // ruleid: vygl.java.file.fileuploadfilename
        return photo.getSubmittedFileName().toLowerCase();
    }

    List<String> receiptFields(ServletFileUpload parser, javax.servlet.http.HttpServletRequest claimRequest) throws Exception {
        List<String> fields = new ArrayList<>();
        List<FileItem> receipts = parser.parseRequest(claimRequest);
        for (FileItem receipt : receipts) {
            // ok: vygl.java.file.fileuploadfilename
            fields.add(receipt.getFieldName());
        }
        return fields;
    }

    String scanField(javax.servlet.http.Part scan) {
        // ok: vygl.java.file.fileuploadfilename
        return scan.getName() + ":" + scan.getContentType();
    }

    String storedName(java.io.File archived) {
        // ok: vygl.java.file.fileuploadfilename
        return archived.getName();
    }
}

package gallery.storage;

import java.nio.file.Path;
import javax.servlet.http.*;
import org.apache.commons.io.FilenameUtils;

public class AlbumPathResolver {

    private static final Path ALBUM_ROOT = Path.of("/srv/gallery/albums");

    String normalizedAlbum(HttpServletRequest visitorRequest) {
        String album = visitorRequest.getParameter("album");
        // ruleid: vygl.java.file.filenameutils
        return FilenameUtils.normalize(album);
    }

    String albumFolder(HttpServletRequest visitorRequest) {
        String picture = visitorRequest.getHeader("X-Picture-Path");
        // ruleid: vygl.java.file.filenameutils
        String folder = FilenameUtils.getFullPath(picture);
        return folder;
    }

    String joinedLocation(HttpServletRequest visitorRequest) {
        // ruleid: vygl.java.file.filenameutils
        return FilenameUtils.concat("/srv/gallery/albums", visitorRequest.getParameter("picture"));
    }

    String defaultCover() {
        // ok: vygl.java.file.filenameutils
        return FilenameUtils.normalize("/srv/gallery/albums/../covers/default.png");
    }

    String pictureExtension(HttpServletRequest visitorRequest) {
        String picture = visitorRequest.getParameter("picture");
        // ok: vygl.java.file.filenameutils
        return FilenameUtils.getExtension(picture);
    }

    String strippedOfExtension(String storedName) {
        // ok: vygl.java.file.filenameutils
        return FilenameUtils.removeExtension(storedName);
    }
}

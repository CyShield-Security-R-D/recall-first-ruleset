package deployer

import (
	"archive/tar"
	"archive/zip"
	"compress/gzip"
	"errors"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"

	securejoin "github.com/cyphar/filepath-securejoin"
)

// Unpacks static-site bundles uploaded by tenants into their web root.

var errEscapes = errors.New("bundle entry escapes the site root")

func unpackSiteZip(bundle, siteRoot string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, entry := range zr.File {
		if entry.FileInfo().IsDir() {
			// ruleid: vygl.go.filesystem.ziparchive
			if err := os.MkdirAll(filepath.Join(siteRoot, entry.Name), 0o750); err != nil {
				return err
			}
			continue
		}
		// ruleid: vygl.go.filesystem.ziparchive
		out, err := os.Create(filepath.Join(siteRoot, entry.Name))
		if err != nil {
			return err
		}
		src, err := entry.Open()
		if err != nil {
			out.Close()
			return err
		}
		_, err = io.Copy(out, io.LimitReader(src, 64<<20))
		src.Close()
		out.Close()
		if err != nil {
			return err
		}
	}
	return nil
}

func unpackSiteTarball(r io.Reader, siteRoot string) error {
	gz, err := gzip.NewReader(r)
	if err != nil {
		return err
	}
	tr := tar.NewReader(gz)
	for {
		hdr, err := tr.Next()
		if err == io.EOF {
			return nil
		}
		if err != nil {
			return err
		}
		switch hdr.Typeflag {
		case tar.TypeSymlink:
			// ruleid: vygl.go.filesystem.ziparchive
			if err := os.Symlink(hdr.Linkname, filepath.Join(siteRoot, hdr.Name)); err != nil {
				return err
			}
		case tar.TypeReg:
			// ruleid: vygl.go.filesystem.ziparchive
			f, err := os.OpenFile(siteRoot+"/"+hdr.Name, os.O_CREATE|os.O_TRUNC|os.O_WRONLY, 0o640)
			if err != nil {
				return err
			}
			_, err = io.Copy(f, io.LimitReader(tr, 64<<20))
			f.Close()
			if err != nil {
				return err
			}
		}
	}
}

func unpackCheckedTarball(r io.Reader, siteRoot string) error {
	tr := tar.NewReader(r)
	for {
		hdr, err := tr.Next()
		if err == io.EOF {
			return nil
		}
		if err != nil {
			return err
		}
		if !filepath.IsLocal(hdr.Name) {
			continue
		}
		if hdr.Typeflag == tar.TypeSymlink {
			// the entry name is checked, the link target is not
			// ruleid: vygl.go.filesystem.ziparchive
			if err := os.Symlink(hdr.Linkname, filepath.Join(siteRoot, hdr.Name)); err != nil {
				return err
			}
			continue
		}
		// todook: vygl.go.filesystem.ziparchive
		f, err := os.OpenFile(filepath.Join(siteRoot, hdr.Name), os.O_CREATE|os.O_WRONLY, os.FileMode(hdr.Mode))
		if err != nil {
			return err
		}
		_, err = io.Copy(f, io.LimitReader(tr, 64<<20))
		f.Close()
		if err != nil {
			return err
		}
	}
}

func unpackFlatZip(bundle, siteRoot string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, entry := range zr.File {
		leaf := filepath.Base(entry.Name)
		// todook: vygl.go.filesystem.ziparchive
		out, err := os.Create(filepath.Join(siteRoot, leaf))
		if err != nil {
			return err
		}
		out.Close()
	}
	return nil
}

func unpackWithSecureJoin(bundle, siteRoot string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, entry := range zr.File {
		target, err := securejoin.SecureJoin(siteRoot, entry.Name)
		if err != nil {
			return err
		}
		// todook: vygl.go.filesystem.ziparchive
		out, err := os.Create(target)
		if err != nil {
			return err
		}
		out.Close()
	}
	return nil
}

func unpackRejectingDotDot(r io.Reader, siteRoot string) error {
	tr := tar.NewReader(r)
	for {
		hdr, err := tr.Next()
		if err != nil {
			return err
		}
		if strings.Contains(hdr.Name, "..") {
			return errEscapes
		}
		// todook: vygl.go.filesystem.ziparchive
		if err := os.MkdirAll(filepath.Join(siteRoot, filepath.Dir(hdr.Name)), 0o750); err != nil {
			return err
		}
	}
}

func unpackRootedNames(bundle, siteRoot string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, entry := range zr.File {
		// todook: vygl.go.filesystem.ziparchive
		rooted := filepath.Join("/", entry.Name)
		// todook: vygl.go.filesystem.ziparchive
		out, err := os.Create(filepath.Join(siteRoot, rooted))
		if err != nil {
			return err
		}
		out.Close()
	}
	return nil
}

func unpackWithPrefixGuard(bundle, siteRoot string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	base := filepath.Clean(siteRoot) + string(os.PathSeparator)
	for _, entry := range zr.File {
		// joined only to be checked on the next line
		// todook: vygl.go.filesystem.ziparchive
		target := filepath.Join(siteRoot, entry.Name)
		if !strings.HasPrefix(target, base) {
			return errEscapes
		}
		// todook: vygl.go.filesystem.ziparchive
		out, err := os.Create(target)
		if err != nil {
			return err
		}
		out.Close()
	}
	return nil
}

func unpackNumbered(bundle, spoolDir string) error {
	zr, err := zip.OpenReader(bundle)
	if err != nil {
		return err
	}
	defer zr.Close()
	for idx := range zr.File {
		// the name comes from the loop counter, not from the archive
		// todook: vygl.go.filesystem.ziparchive
		out, err := os.Create(filepath.Join(spoolDir, fmt.Sprintf("part-%04d.bin", idx)))
		if err != nil {
			return err
		}
		out.Close()
	}
	return nil
}

func unpackViaStaging(r io.Reader, siteRoot string) error {
	tr := tar.NewReader(r)
	for {
		hdr, err := tr.Next()
		if err != nil {
			return err
		}
		tmp, err := os.CreateTemp(siteRoot, ".staging-*")
		if err != nil {
			return err
		}
		_, err = io.Copy(tmp, io.LimitReader(tr, 64<<20))
		tmp.Close()
		if err != nil {
			return err
		}
		// todoruleid: vygl.go.filesystem.ziparchive
		if err := os.Rename(tmp.Name(), siteRoot+"/"+hdr.Name); err != nil {
			return err
		}
	}
}

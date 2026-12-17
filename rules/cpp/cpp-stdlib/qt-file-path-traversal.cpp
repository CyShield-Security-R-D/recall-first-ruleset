#include <QFile>
#include <QFileInfo>
#include <QDir>
#include <QSaveFile>
#include <QString>
#include <vector>
#include <httplib.h>

void read_qfile(const httplib::Request &req) {
    QString name = QString::fromStdString(req.get_param_value("file"));
    QString path = QString("/srv/data/") + name;
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile f(path);
    f.open(QIODevice::ReadOnly);
}

void set_file_name(const httplib::Request &req) {
    QString name = QString::fromStdString(req.get_header_value("X-File"));
    QString path = QString("/srv/data/") + name;
    QFile f;
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    f.setFileName(path);
}

void remove_static(const httplib::Request &req) {
    QString path = QString("/srv/uploads/") + QString::fromStdString(req.get_param_value("name"));
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile::remove(path);
}

void copy_static(const httplib::Request &req) {
    QString src = QString("/srv/data/") + QString::fromStdString(req.get_param_value("src"));
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile::copy(src, "/tmp/out");
}

void fileinfo_tainted(const httplib::Request &req) {
    QString path = QString("/srv/data/") + QString::fromStdString(req.get_param_value("f"));
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFileInfo fi(path);
    (void)fi;
}

void savefile_tainted(const httplib::Request &req) {
    QString path = QString("/srv/data/") + QString::fromStdString(req.get_param_value("f"));
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QSaveFile sf(path);
    (void)sf;
}

void mkpath_tainted(const httplib::Request &req) {
    QString name = QString::fromStdString(req.get_param_value("dir"));
    QDir d("/srv/data");
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    d.mkpath(QString("/srv/data/") + name);
}

void qdir_ctor_argv(char **argv) {
    QString path = QString("/srv/") + QString(argv[1]);
    // ruleid: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QDir d(path);
    (void)d;
}

void read_safe(const httplib::Request &req) {
    QString name = QString::fromStdString(req.get_param_value("file"));
    QString joined = QString("/srv/data/") + name;
    QString clean = QDir::cleanPath(joined);
    if (!clean.startsWith("/srv/data/")) return;
    // ok: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile f(clean);
    f.open(QIODevice::ReadOnly);
}

void open_constant() {
    // ok: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile f("/etc/app/config.ini");
    f.open(QIODevice::ReadOnly);
}

// A non-argv container subscript is not a CLI source (the old catch-all
// `$ARGV[$I]` used to flag this).
void open_from_names_vec() {
    std::vector<QString> names = {"/etc/app/a.ini", "/etc/app/b.ini"};
    // ok: vygl.cpp.cpp-stdlib.qt-file-path-traversal
    QFile f(names[0]);
    f.open(QIODevice::ReadOnly);
}

import express from 'express';
import { join, basename } from 'node:path';
import serveIndex from 'serve-index';

const portal = express();
const uploadsRoot = join(__dirname, 'uploads');

// ruleid: vygl.javascript.express.directory-listing
portal.use('/uploads', express.static(uploadsRoot), serveIndex(uploadsRoot, { icons: true }));

// ruleid: vygl.javascript.express.directory-listing
const browseLogs = serveIndex('/var/log/portal');
portal.use('/logs', requireAdmin, browseLogs);

// ruleid: vygl.javascript.express.directory-listing
portal.use(serveIndex('public/reports'));

// ok: vygl.javascript.express.directory-listing
portal.use('/assets', express.static(join(__dirname, 'assets'), { index: false }));

// ok: vygl.javascript.express.directory-listing
portal.use('/docs', express.static('docs', { dotfiles: 'deny', maxAge: '1h' }));

// ok: vygl.javascript.express.directory-listing
portal.get('/reports/:name', (req, res) => {
  res.sendFile(basename(req.params.name), { root: 'public/reports' });
});

portal.listen(8080);

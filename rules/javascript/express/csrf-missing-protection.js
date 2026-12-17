const express = require('express');
const csurf = require('csurf');

const storefront = express();
const accountRoutes = express.Router();
const csrfProtection = csurf({ cookie: true });

// ruleid: vygl.javascript.express.csrf-missing-protection
storefront.post('/cart/items', (req, res) => {
  res.json(addToCart(req.session.cartId, req.body.sku));
});

// ruleid: vygl.javascript.express.csrf-missing-protection
accountRoutes.delete('/addresses/:addressId', requireLogin, function (req, res) {
  removeAddress(req.user.id, req.params.addressId);
  res.sendStatus(204);
});

// ruleid: vygl.javascript.express.csrf-missing-protection
accountRoutes.patch('/profile', async (req, res) => {
  res.json(await updateProfile(req.user.id, req.body));
});

// ok: vygl.javascript.express.csrf-missing-protection
storefront.put('/cart/coupon', csrfProtection, (req, res) => {
  res.json(applyCoupon(req.session.cartId, req.body.code));
});

// ok: vygl.javascript.express.csrf-missing-protection
accountRoutes.post('/password', requireLogin, csurf({ cookie: true }), function (req, res) {
  changePassword(req.user.id, req.body.next);
  res.redirect('/account');
});

// ok: vygl.javascript.express.csrf-missing-protection
storefront.get('/cart', (req, res) => {
  res.render('cart', { cart: loadCart(req.session.cartId) });
});

const backOffice = express.Router();
backOffice.use(csrfProtection);
// todook: vygl.javascript.express.csrf-missing-protection
backOffice.post('/refunds', (req, res) => {
  res.json(issueRefund(req.body.orderId));
});

storefront.use('/account', accountRoutes);
storefront.use('/back-office', backOffice);

# ShopSphere Business Workflows

## Customer purchase journey
1. Customer registers or logs in.
2. Customer browses and searches the product catalogue.
3. Customer checks product price and stock.
4. Customer adds one or more products to the cart.
5. Customer changes quantities or removes cart items.
6. Customer submits a delivery address and payment method.
7. System creates an order and payment record.
8. Inventory is reduced after successful checkout.
9. Customer views order details and payment status.

## Admin inventory journey
1. Administrator logs in.
2. Administrator creates a product.
3. Administrator adjusts stock.
4. Customer catalogue reflects current stock.

## Business rules to validate
- A customer cannot access a cart without authentication.
- A customer cannot access admin-only endpoints.
- Product quantity must be positive.
- Cart quantity cannot exceed available stock.
- An out-of-stock product cannot be added to a cart.
- Checkout cannot proceed with an empty cart.
- Order total equals sum of item price multiplied by quantity.
- Successful demo-card checkout is marked paid.
- Cash-on-delivery checkout is marked pending.
- Checkout reduces product stock.
- A customer can only view their own orders.

## Deliberate learning limitations
This is a simulated store: demo tokens are not secure, passwords are not hashed,
payment is not connected to a gateway, and there is no shipping, tax, coupon,
refund, or production-grade concurrency implementation. Do not use real personal
or payment data.

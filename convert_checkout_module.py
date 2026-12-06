from pathlib import Path
import re

jsx_path = Path('src/Homepage components/CheckoutPage.jsx')
css_path = Path('src/Homepage components/Homepage components style/CheckoutSection.module.css')

jsx = jsx_path.read_text(encoding='utf-8')
css = css_path.read_text(encoding='utf-8')

jsx = jsx.replace("import styles from './Homepage components style/CheckoutSection.css'", "import styles from './Homepage components style/CheckoutSection.module.css'")

replacements = {
    'checkout-section': 'checkoutSection',
    'containers-wrapper': 'containersWrapper',
    'information-details': 'informationDetails',
    'personal-info': 'personalInfo',
    'input-fields': 'inputFields',
    'shipping-info': 'shippingInfo',
    'billing-address': 'billingAddress',
    'similar-address': 'similarAddress',
    'delivery-methods': 'deliveryMethods',
    'delivery-type': 'deliveryType',
    'delivery-price': 'deliveryPrice',
    'error-msg': 'errorMsg',
    'payment-btn': 'paymentBtn',
    'arrow-cont': 'arrowCont',
    'arrow': 'arrow',
    'shopping-bag-details': 'shoppingBagDetails',
    'review-line': 'reviewLine',
    'free-shipping-cont': 'freeShippingCont',
    'green-icon': 'greenIcon',
    'red-icon': 'redIcon',
    'truck-icon': 'truckIcon',
    'qualified-shipping': 'qualifiedShipping',
    'not-qualified-shipping': 'notQualifiedShipping',
    'empty-cart': 'emptyCart',
    'product-image': 'productImage',
    'product-details': 'productDetails',
    'name-qty-cont': 'nameQtyCont',
    'product-name': 'productName',
    'product-quantity': 'productQuantity',
    'product-price': 'productPrice',
    'price-container': 'priceContainer',
    'promocode-cont': 'promoCodeCont',
    'promo-btn': 'promoBtn',
    'discount-cont': 'discountCont',
    'shipping-cont': 'shippingCont',
    'cart-total-cont': 'cartTotalCont',
    'checkout-total-cont': 'checkoutTotalCont',
    'total': 'total',
    'price': 'price',
    'heading': 'heading',
    'homepageRedirection': 'homepageRedirection',
}

for old, new in replacements.items():
    jsx = re.sub(rf'className=("|\')({re.escape(old)})("|\')', rf'className={{styles.{new}}}', jsx)
    jsx = re.sub(rf'className=\{{styles\.{re.escape(old)}\}}', rf'className={{styles.{new}}}', jsx)

jsx = jsx.replace("className={disabled ? 'disabled' : 'payment-btn'}", "className={styles.paymentBtn}")
jsx = jsx.replace("className={cartTotalAmount >= 100000 ? \"green-icon\" : \"red-icon\"}", "className={cartTotalAmount >= 100000 ? styles.greenIcon : styles.redIcon}")
jsx = jsx.replace("className='icon'", "className={styles.icon}")
jsx = jsx.replace("className='arrow'", "className={styles.arrow}")
jsx = re.sub(r'className=(""|\'\')', '', jsx)
jsx = re.sub(r'onClick=\{disabled \? undefined : handleLoginStatus\(\)\}', 'onClick={disabled ? undefined : handleLoginStatus}', jsx)

for old, new in replacements.items():
    css = re.sub(rf'(?<![\w-]){re.escape(old)}(?![\w-])', new, css)

css = css.replace('.method::hover', '.method:hover')

if '.icon {' not in css:
    css += '\n\n.icon {\n  display: inline-flex;\n  align-items: center;\n}\n'

jsx_path.write_text(jsx, encoding='utf-8')
css_path.write_text(css, encoding='utf-8')
print('checkout module conversion complete')

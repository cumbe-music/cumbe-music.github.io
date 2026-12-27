import { ui } from '../i18n/utils';
import type { Language } from '../i18n/utils';

// Email link for booking requests, with the message already started in the page language
export function bookingMailto(lang: Language) {
  const { subject, body } = ui[lang].booking.email;
  return `mailto:cumbe.berlin@proton.me?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body.join('\r\n'))}`;
}

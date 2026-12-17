(() => {
  "use strict";

  const { productionOrigin, gtmId, gaId } = document.documentElement.dataset;
  if (location.protocol !== "https:" || location.origin !== productionOrigin ||
      !/^GTM-[A-Z0-9]+$/.test(gtmId ?? "") || !/^G-[A-Z0-9]+$/.test(gaId ?? "")) return;

  const canonical = document.querySelector('link[rel="canonical"]');
  if (!canonical) return;
  const canonicalUrl = new URL(canonical.href);
  if (canonicalUrl.origin !== location.origin) return;
  canonicalUrl.search = "";
  canonicalUrl.hash = "";

  const choiceKey = "website-statistieken-v1:" + gaId;
  const validityMs = 183 * 24 * 60 * 60 * 1000;
  const allowedActions = new Set(["contact_click", "booking_click"]);
  const dialog = document.querySelector("[data-keuze]");
  const settings = document.querySelector("[data-keuze-open]");
  const notice = document.querySelector("[data-keuze-melding]");
  if (!dialog || !settings || !notice || typeof dialog.showModal !== "function") return;

  let enabled = false;

  function readChoice() {
    try {
      const saved = JSON.parse(localStorage.getItem(choiceKey));
      if (!saved || !Number.isFinite(saved.expires) || saved.expires <= Date.now()) return null;
      return saved.value === "ja" || saved.value === "nee" ? saved.value : null;
    } catch {
      return null;
    }
  }

  function publish(event, fields = {}) {
    window.dataLayer.push({ event, ...fields });
  }

  function enableTracking() {
    if (enabled || readChoice() !== "ja") return;
    enabled = true;
    window["ga-disable-" + gaId] = false;
    window.dataLayer = window.dataLayer || [];
    function queueConsent() {
      window.dataLayer.push(arguments);
    }
    queueConsent("consent", "default", {
      analytics_storage: "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
    });
    queueConsent("consent", "update", { analytics_storage: "granted" });
    window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
    publish("website_analytics_ready");
    publish("website_page_view", {
      website_event_name: "page_view",
      website_page_location: canonicalUrl.href,
    });
    const loader = document.createElement("script");
    loader.async = true;
    loader.referrerPolicy = "no-referrer";
    loader.src = "https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(gtmId);
    document.head.append(loader);
  }

  function disableTracking() {
    window["ga-disable-" + gaId] = true;
    const streamCookie = "_ga_" + gaId.slice(2);
    for (const name of ["_ga", streamCookie]) {
      document.cookie = name + "=; Max-Age=0; Path=/; Secure";
      document.cookie = name + "=; Max-Age=0; Path=/; Secure; Domain=" + location.hostname;
    }
    if (enabled) {
      enabled = false;
      location.reload();
    }
  }

  function saveChoice(value) {
    try {
      localStorage.setItem(choiceKey, JSON.stringify({ value, expires: Date.now() + validityMs }));
    } catch {
      notice.hidden = false;
      if (value === "nee") {
        // Expire the cached grant even when a write to storage fails.
        try { localStorage.removeItem(choiceKey); } catch { /* browser blocks storage */ }
        if (readChoice() === "ja") {
          enabled = false;
          window["ga-disable-" + gaId] = true;
          return;
        }
        disableTracking();
      }
      return;
    }

    dialog.close();
    if (value === "ja") enableTracking();
    else disableTracking();
  }

  settings.hidden = false;
  settings.addEventListener("click", () => {
    notice.hidden = true;
    dialog.showModal();
  });
  for (const button of dialog.querySelectorAll("[data-keuze-waarde]")) {
    button.addEventListener("click", () => saveChoice(button.dataset.keuzeWaarde));
  }
  document.addEventListener("click", (event) => {
    const action = event.target instanceof Element
      ? event.target.closest("[data-meetactie]")?.dataset.meetactie
      : undefined;
    if (enabled && readChoice() === "ja" && allowedActions.has(action)) {
      publish("website_primary_action", {
        website_event_name: action,
        website_page_location: canonicalUrl.href,
      });
    }
  });
  window.addEventListener("storage", (event) => {
    if (enabled && (event.key === choiceKey || event.key === null) && readChoice() !== "ja") {
      disableTracking();
    }
  });

  if (readChoice() === "ja") enableTracking();
  else if (readChoice() !== "nee") dialog.showModal();
})();

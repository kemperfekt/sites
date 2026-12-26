// Page counter (ADR-0037 and ADR-0038 in attentionmatters-dev/fruehlux), the only script
// of the pages. It sends the page address, the domain the visit comes from,
// campaign parameters and clicks on contact links to our own domain. It sets no
// cookies, stores nothing and reads nothing else in the browser. The privacy
// statement describes exactly this: change both together.
(function () {
  "use strict";
  var script = document.currentScript;
  var domain = script.dataset.domain;
  // Not on local previews, and not for browsers that ask not to be tracked.
  if (location.hostname !== domain) return;
  if (navigator.doNotTrack === "1" || navigator.globalPrivacyControl) return;

  function page() {
    var campaign = new URLSearchParams();
    new URLSearchParams(location.search).forEach(function (value, key) {
      if (/^utm_(source|medium|campaign|content|term)$/.test(key)) campaign.set(key, value);
    });
    var query = campaign.toString();
    return location.pathname + (query ? "?" + query : "");
  }

  function source() {
    try {
      var from = new URL(document.referrer);
      return from.hostname === domain ? "" : from.origin + "/";
    } catch (e) {
      return "";
    }
  }

  function send(name) {
    var payload = { website: script.dataset.website, hostname: domain, url: page(), referrer: source() };
    if (name) payload.name = name;
    fetch("/api/send", {
      method: "POST",
      body: JSON.stringify({ type: "event", payload: payload }),
      keepalive: true,
      credentials: "omit",
    }).catch(function () {});
  }

  function contact(link) {
    if (link.protocol === "mailto:") return "contact-email";
    if (link.protocol === "tel:") return "contact-phone";
    if (/(^|\.)linkedin\.com$/.test(link.hostname)) return "contact-linkedin";
    // The profile only, not the links to single repositories.
    if (link.hostname === "github.com" && /^\/[^/]+\/?$/.test(link.pathname)) return "contact-github";
    return "";
  }

  function clicked(event) {
    // auxclick with button 1: opened in a new tab with the middle button.
    if (event.type === "auxclick" && event.button !== 1) return;
    var link = event.target instanceof Element && event.target.closest("a[href]");
    var name = link && contact(link);
    if (name) send(name);
  }

  document.addEventListener("click", clicked);
  document.addEventListener("auxclick", clicked);
  send();
})();

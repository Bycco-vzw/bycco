const _l = window.location;
console.log("checking hostname", l.hostname);
if (_l.hostname == "bycco.be") {
  console.log("redirecting");
  location.replace(`${l.protocol}//www.bycco.be${_l.pathname}${_l.search}`);
}

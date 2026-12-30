// Pack-owned rules; never load configuration code from the audited checkout.
module.exports = {
  forbidden: [
    {name: "koa-no-circular", severity: "warn", from: {}, to: {circular: true}},
    {name: "koa-unresolved", severity: "warn", from: {}, to: {couldNotResolve: true}}
  ],
  options: {doNotFollow: {path: "node_modules"}, exclude: {path: "(^|/)(node_modules|dist|build|publications/releases)/"}}
};

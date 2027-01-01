// Retired in reviewer mode; no credentials, localStorage or network requests.
const disabled = async () => { throw new Error("Legacy clinical/operational API disabled in research reviewer mode"); };
export default { get:disabled, post:disabled, put:disabled, patch:disabled, delete:disabled };

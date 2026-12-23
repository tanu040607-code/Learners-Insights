import { getJSON } from "./api.js";

getJSON("/classes").then((classes) => console.log(classes));
getJSON("/classes/999/summary").catch((err) => console.error(err.message));
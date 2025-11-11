import { html, render } from "https://cdn.jsdelivr.net/npm/lit-html@3.3.1/+esm";

// This is a lit-html template function. It returns a lit-html template.
const helloTemplate = (name) => html`<div>Hello ${name}!</div>`;

// This renders <div>Hello Steve!</div> to the document body
render(helloTemplate("KentaW"), document.body);

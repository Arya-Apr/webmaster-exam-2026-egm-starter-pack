1. Give the full name of these acronyms. [0.5 marks each]  
   HTML - Hypertext Markup Language  
   CSS - Cascading Style Sheets  
   HTTP - Hypertext Transfer Protocol  
   DNS - Domain Name Server  
   API - Application Programming Interface  
   CDN - Content Delivery Network

2. JPEG, GIF, HEIC and WEBP are all image file formats. Which one would you use on atlas, and why?  
   A. I would standardise on WEBP for all non-icon raster imagery (hero banners, event photos, illustrations), with JPEG reserved only where true lossless or vector is required, and avoid HEIC and GIF entirely for primary content. WEBP gives much smaller files than JPEG and GIF at the same visual quality, supports transparency and animation, and is supported in essentially all modern browsers, which improves page speed and Core Web Vitals. HEIC has very poor browser support and is meant for device storage, not direct web delivery, so it is a bad choice for atlas.

3. What is a CDN? Why are CDNs used, and which service does Redbrick use as its CDN?  
   A. A CDN (Content Delivery Network) is a geographically distributed network of servers that cache and serve web content (like images, CSS, JS, video) from locations closer to users, instead of always hitting the origin server. Redbrick uses MinIO object storage which is S3 compatible with a Traefik route to optimise access.

4. What port does HTTPS normally run on, and why is HTTPS preferred over HTTP?  
   A. HTTPS normally runs on TCP port 443. It is preferred over HTTP because it encrypts all communication using TLS/SSL, protecting data from eavesdropping, tampering, and man-in-the-middle attacks—essential for any site handling credentials, personal info, or compliance. HTTP sends everything in plaintext, making it trivially interceptable on shared networks.

5. Give the official (as per RFC 2616) name for these HTTP response codes. [0.5 marks each]  
   200 - OK  
   302 - Found  
   400 - Bad Request  
   403 - Forbidden  
   404 - Not Found  
   500 - Internal Server Error

6. Describe one thing you can do to make a website more accessible to screen readers. Explain why it helps.  
   A. Use semantic HTML elements like `<header>`, `<nav>`, `<main>`, `<section>`, and proper heading tags (`<h1>` to `<h6>` in logical order).
   This helps because screen readers parse semantic markup to build a navigable document outline, letting users jump between sections via shortcuts and understand page structure without visual cues, making content comprehension faster and more intuitive.

7. Briefly explain what XML and JSON are. Why are these formats commonly used in web development? In what situation might you use MessagePack over JSON?  
   A. XML (eXtensible Markup Language) is a tag-based, hierarchical markup format for structured data/documents, using `<element>` tags with attributes and nesting. JSON (JavaScript Object Notation) is a lightweight key-value format using { "key": "value" } objects and arrays, derived from JavaScript syntax. Both enable structured data interchange between client/server (AJAX APIs/configs). JSON is compact, fast to parse natively in JS/Python/etc., and human-readable; XML offers schemas/namespaces for validation but is more verbose/heavy. Using MessagePack over JSON is needed when bandwidth/latency is critical (e.g. in IoT), as it binary-encodes the same data structures ~30-50% smaller with faster serialization, while remaining language-agnostic.

---

### Atlas Infrastructure

1. What is eleventy?  
   A. Eleventy (aka 11ty) is a simple, fast, Node.js-based static site generator that builds static HTML/CSS/JS websites from templates and data files. It processes content using multiple templating languages in your existing directory structure, with zero-config setup by default, and outputs production-ready static files to a `\_site` folder.

2. What does this Nomad JobSpec file do?  
   A. Nomad JobSpec deploys the Amikon website as a containerised service on Redbrick's Nomad cluster.
   - Key components
     - Job/group/task structure: Single group "ams-amikon" with task "amikon-node" using Docker driver, pulling ghcr.io/dcuams/amikon-site-v2:latest (Node.js app).
       ​
     - Networking: Dynamic port "http" mapped to container port 3000, with health check on / every 10s.

   Traefik integration: Tags enable Traefik routing for amikon.me / www.amikon.me on web/websecure entrypoints, with Let's Encrypt TLS, www-redirect middleware, and permanent redirects.

   Secrets: Template injects Vault secrets into .env for the app.

   Resources: Minimal CPU/memory limits, auto-restart on failure.

   This is a production Nomad job for hosting a society website behind Traefik, with auto‑TLS and secret management—typical for Redbrick's Aperture platform.

3. What is traefik? What do Redbrick use it for? Why would we use it over something else?  
   A. Traefik is a modern, open‑source HTTP/TCP reverse proxy and load balancer that auto‑configures routes dynamically by watching orchestrator APIs (Docker, Nomad, Kubernetes). Redbrick uses central ingress/edge router on their Bastion VM for the Aperture platform (Nomad cluster), handling all public traffic to services like atlas via tags in job specs, with auto‑TLS via Let's Encrypt. Over other alternatives like nginx or HAProxy, traefik provides zero‑config service discovery and hot reloads, native Nomad/Consul integration, built‑in ACME certs/middlewares, and simpler YAML/HCL tags vs manual static configs—ideal for dynamic container environments.

4. Given this (shortened) committee list, write a simple nunjucks template to turn it into a HTML table.

   ```
   var committee = [
   { username: "wizzdom", position: "chair" },
   { username: "pluto", position: "vice-chair" },
   { username: "aoife", position: "secretary" },
   { username: "nova", position: "treasurer" },
   { username: "mad", position: "PRO" },
   { username: "jstkamil", position: "GDO" },
   ];
   ```  

   A.

   ```
   <table>
   <thead>
       <tr>
       <th>Username</th>
       <th>Position</th>
       </tr>
   </thead>
   <tbody>
       {%- for member in committee %}
       <tr>
       <td>{{ member.username }}</td>
       <td>{{ member.position }}</td>
       </tr>
       {%- endfor %}
   </tbody>
   </table>
   ```

   This Nunjucks template loops over the committee array, outputting each member's username and position as table rows with proper semantic `<thead>`/`<tbody>`.

---

### Last Question

1. Why would you like to be the Webmaster for Redbrick? What would you do with your newfound power?  
   A. I would love to be Redbrick's Webmaster to contribute directly to our society's digital presence, leveraging my data science background and hands-on experience with atlas (Eleventy/Nunjucks templating, Nomad deployments) to modernise infrastructure while upholding our hacker ethos.
   With the role, I would:
   - Standardise WebP images, implement lazy loading, and add semantic HTML/alt text for WCAG‑level accessibility, reducing load times by 30-50% and improving screen reader usability.

   - EStreamline Nomad JobSpecs with Traefik middleware for better caching/redirects, and create reusable Nunjucks components for committee tables/events.

   - Audit MinIO/cdn.redbrick.dcu.ie for static assets, explore progressive enhancement for atlas, and document best practices on the wiki to empower members.

   This empowers Redbrick's community to focus on events/hacks while I handle the tech stack reliably.

---

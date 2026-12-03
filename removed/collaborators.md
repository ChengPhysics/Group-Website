# Removed from people/index.html at the group's request

The Collaborators section was deleted from the Team page. Its content is kept
here so nothing is lost if it is ever wanted back.

## Collaborators

Long-standing collaborators on the dipolar Rydberg array platform.

- **Prof. Antoine Browaeys** — Institut d'Optique Graduate School, France
- **Dr. Thierry Lahaye** — Institut d'Optique Graduate School, France
- **Prof. Norman Y. Yao** — Harvard University, USA
- **Prof. Li You** — Tsinghua University, China
- **Prof. Meng Khoon Tey** — Tsinghua University, China

## Restoring it

Paste this before the closing `</main>` in `people/index.html`:

```html
<!-- ===================== COLLABORATORS ============================ -->
  <section class="section section--rule">
    <div class="container">
      <div class="split">
        <div>
          <h2>Collaborators</h2>
          <p style="font-size:0.9375rem">
            Long-standing collaborators on the dipolar Rydberg array platform.
          </p>
        </div>
        <ul class="member-list" style="margin-top:0">
          <li><strong>Prof. Antoine Browaeys</strong><span>Institut d'Optique Graduate School, France</span></li>
          <li><strong>Dr. Thierry Lahaye</strong><span>Institut d'Optique Graduate School, France</span></li>
          <li><strong>Prof. Norman Y. Yao</strong><span>Harvard University, USA</span></li>
          <li><strong>Prof. Li You</strong><span>Tsinghua University, China</span></li>
          <li><strong>Prof. Meng Khoon Tey</strong><span>Tsinghua University, China</span></li>
        </ul>
      </div>
    </div>
  </section>
```

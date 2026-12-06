# Sections removed from people/index.html

Both were hidden at the group's request. The markup below is verbatim, so
either block can be pasted back into `people/index.html`.

- **Postdocs** — the group has no postdocs at the moment. It sat inside the
  "Group members" section, immediately before the PhD Students heading.
  `img/people/postdoc.jpg` is its portrait slot.
- **Alumni** — held only a placeholder entry. It was its own `<section>` just
  before the closing `</main>`.

## Restoring the Postdocs block

Paste it after the `</div>` that closes the Principal Investigator block,
before the PhD Students heading.

```html
<h2 class="cat">Postdocs</h2>
      <div class="people-grid">

        <article class="member">
          <div class="member__photo member__photo--placeholder">img/people/postdoc.jpg</div>
          <div>
            <h3 class="member__name"><span class="member__degree">Dr.</span> Postdoc Name</h3>
            <p class="member__role">Postdoc · since 2025</p>
            <p class="member__note">
              Works on the tweezer apparatus, with a focus on optical
              addressing and single-site readout.
            </p>
            <p class="member__links"><a href="mailto:postdoc@iphy.ac.cn">Email</a></p>
          </div>
        </article>

      </div>
```

## Restoring the Alumni block

Paste it just before the closing `</main>`.

```html
<!-- ===================== ALUMNI ==================================== -->
  <section class="section section--alt section--rule">
    <div class="container">
      <h2 class="cat">Alumni</h2>
      <ul class="member-list">
        <li><strong>Former Member</strong><span>Role · years · now at …</span></li>
      </ul>
    </div>
  </section>
```

## Removed placeholder: second PhD student

Deleted from the PhD Students grid — it was a placeholder with no real
member behind it. `img/people/phd2.jpg` was its portrait slot. Paste it back
inside the PhD Students `<div class="people-grid">`, after the Yuchen Guo
card, if that slot is ever needed again.

```html
<article class="member">
          <div class="member__photo member__photo--placeholder">img/people/phd2.jpg</div>
          <div>
            <h3 class="member__name">PhD Student Name</h3>
            <p class="member__role">PhD · since 2025</p>
            <p class="member__note">
              Works on laser-addressed arrays and topological phases.
            </p>
          </div>
        </article>
```

## Removed: the "Who we are" page header

Deleted from the top of people/index.html. The Team page now begins directly
with the Principal Investigator block. Paste this back inside `<main>`,
before the first `<section>`, if the page ever needs an introduction again.

```html
<section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Team</span>
        <h1 style="font-size:clamp(2rem,4vw,3rem)">Who we are</h1>
        <p>
          We are a small, hands-on experimental group. Everyone here spends
          time both at the optical table and in the analysis code.
        </p>
      </div>
    </div>
  </section>
```

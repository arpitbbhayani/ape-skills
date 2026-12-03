# Pattern: Wireframe of a screen that is not built

**Use** when a design changes what a person will see or do, and the reviewer has to judge whether the API or data model is enough to build that screen on. Draw layout and content only: the fields, the controls and the one state that matters. **Not** for a screen that exists (use a screenshot the user supplied) and not as visual design.

This is HTML, not SVG, so the text stays selectable and reviewers can comment on a field.

```html
<p>Nothing here is built. These wireframes show layout and content, not visual design.</p>
<figure class="fig wide" id="wf-role">
  <div class="wf">
    <div class="wf-bar"><span>Admin / Roles / support-agent</span><span>3 members hold this role</span></div>
    <div class="wf-body">
      <div class="wf-card">
        <div class="wf-row"><span class="wf-lbl">Resource</span><span class="wf-in">jira/create_issue</span></div>
        <div class="wf-row"><span class="wf-lbl">Only if</span><span class="wf-in">all of ▾</span><span class="wf-note">2 of 20 checks</span></div>
        <div class="wf-grp">
          <div class="wf-row"><span class="wf-in">member.team ▾</span><span class="wf-in">equals ▾</span><span class="wf-in">support</span><span class="wf-note">remove</span></div>
          <div class="wf-row"><span class="wf-btn">+ Check</span></div>
        </div>
        <div class="wf-note">In words: allow when the member's team is support.</div>
        <div class="wf-row"><span class="wf-btn">Try it for a member</span><span class="wf-btn p wf-push">Save</span></div>
      </div>
    </div>
  </div>
  <figcaption><b>Role page.</b> Save sends one <code>PATCH .../roles/{role_id}/policies</code> item. The attribute list offers only keys a member already has, the same rule the API enforces.</figcaption>
</figure>
```

Parts: `.wf-bar` (breadcrumb, then one status on the right), `.wf-body`, `.wf-card` (a panel), `.wf-row` (one line of a form), `.wf-lbl` (field label), `.wf-in` (an input or a value, in mono), `.wf-btn` and `.wf-btn.p` (the primary action, at most one per screen), `.wf-grp` (an indented group), `.wf-note` (helper text), `.wf-h` (a result headline), `.wf-yes` and `.wf-no` (a result word, which must say the result), `.wf-push` (push to the right edge).

Tips:
- Fill every field with the page's running example, never "Lorem" or "value".
- The caption says which call or table each screen reads and writes. A screen that maps to nothing in the design is a finding, not a caption.
- Close the section with a short list of what the screens need that the design does not have yet. That list is the reason to draw them.
- Say once, above the first wireframe, that nothing is built and what ships in this version.
- One to three screens. A screen per endpoint is a product spec, not a design doc.

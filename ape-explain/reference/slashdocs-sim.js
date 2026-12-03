/* look.sh SLASHDOCS=1: stands in for what the Slashdocs reader adds to a page, so its effect shows in screenshots.
   It adds the copy-link button Slashdocs puts in every heading, with Slashdocs' own rules and placement logic,
   and draws the "#" at full strength (in the reader it shows on hover). Copied from the reader's render bridge;
   if the reader changes, update this file from it. */
(function(){var d=document,st=d.createElement('style');
st.textContent='.slashdocs-heading-link{position:absolute!important;box-sizing:border-box!important;width:1.2em!important;margin:0!important;margin-inline-start:-1.2em!important;padding:0!important;border:0!important;border-radius:4px;background:transparent!important;color:inherit;font:inherit;text-align:center;cursor:pointer}.slashdocs-heading-link.slashdocs-heading-link-end{margin-inline-start:.25em!important}.slashdocs-heading-link::before{content:"#";opacity:.85}';
d.head.appendChild(st);
d.documentElement.setAttribute('data-slashdocs-theme',d.documentElement.getAttribute('data-theme')||'light');
d.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(function(h){var b=d.createElement('button');b.type='button';b.className='slashdocs-heading-link';
  var fits=h.getBoundingClientRect().left>=parseFloat(getComputedStyle(h).fontSize)*1.2;
  if(fits)h.prepend(b);else h.append(b);b.classList.toggle('slashdocs-heading-link-end',!fits);
  var over=b.getBoundingClientRect().right-d.documentElement.clientWidth;if(!fits&&over>0)b.style.translate=(-Math.ceil(over))+'px';});})();

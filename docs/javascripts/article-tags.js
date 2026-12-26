/* Filters the article list by the tag in the address, such as /articles/#tag:careers.
   The list and the tag index come from overrides/blog.html. */
(() => {
  const PREFIX = "#tag:"

  function applyFilter() {
    const status = document.querySelector(".tag-status")
    if (!status) return

    const link = [...document.querySelectorAll(".tag-index a")]
      .find(a => location.hash.startsWith(PREFIX) && a.hash === location.hash)
    const slug = link?.hash.slice(PREFIX.length)

    let shown = 0
    for (const post of document.querySelectorAll(".md-post[data-tags]")) {
      post.hidden = Boolean(link) && !post.dataset.tags.split(" ").includes(slug)
      if (!post.hidden) shown++
    }

    for (const a of document.querySelectorAll(".tag-index a, .md-post .md-tag")) {
      if (link && a.hash === link.hash) a.setAttribute("aria-current", "true")
      else a.removeAttribute("aria-current")
    }

    status.hidden = !link
    if (link) {
      const noun = shown === 1 ? "article" : "articles"
      status.firstElementChild.textContent = `${shown} ${noun} tagged ${link.dataset.tagName}`
    }
  }

  function closePanel() {
    const toggle = document.getElementById("__toc")
    if (toggle) toggle.checked = false
  }

  // The theme keeps the old scroll position when an address ends in a hash it can't find on the page
  let startAtTop = false
  document.addEventListener("click", event => {
    if (event.target.closest?.(".md-content--post .md-tag")) startAtTop = true
  })

  // Runs before the theme's own link handling. "Show all" and the active tag both clear the filter.
  document.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
    const link = event.target.closest?.(".tag-status a, .tag-index a, .md-post--excerpt .md-tag")
    if (!link) return
    event.preventDefault()
    event.stopPropagation()

    const clear = link.matches(".tag-status a, [aria-current]")
    history.pushState(null, "", clear ? location.pathname + location.search : link.hash)
    applyFilter()
    closePanel()
    if (link.matches(".tag-status a")) document.getElementById("__skip")?.focus({ preventScroll: true })
    window.scrollTo(0, 0)
  }, true)

  window.addEventListener("hashchange", applyFilter)
  document$.subscribe(() => {
    applyFilter()
    if (startAtTop && document.querySelector(".tag-status")) window.scrollTo(0, 0)
    startAtTop = false
  })
})()

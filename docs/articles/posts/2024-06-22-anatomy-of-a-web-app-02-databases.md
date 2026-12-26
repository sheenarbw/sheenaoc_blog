---
date: 2024-07-14
slug: 2024-06-22-anatomy-of-a-web-app-00-toc/02-databases
tags:
  - web development
  - junior developers
---

# Anatomy of a web app - part 2 - Databases

!!! info ""

    This is the second part of a series of articles that give a high-level overview how web applications work. You can find the rest of the articles in this series [here](2024-06-22-anatomy-of-a-web-app-00-toc.md).

    I originally wrote this series of articles as curriculum content for [Umuzi](https://www.umuzi.org). I'm republishing them here with permission.

In the last part of our story, you successfully accessed the home page of an online store. You saw how your browser requested a bunch of files from the server and then interpreted those files to draw a user interface.

<!-- more -->

## The story continues 

Since you are looking for a toaster, you make use of the "search" function on the website. You type in the word "toaster" and click the "search" button. 

You get redirected to a new page. It looks pretty different. 

![Takealot search results for the word toaster](../../assets/articles/2024-06-22-anatomy-of-a-web-app-02-databases/toaster-search-results.png)

### The URL

The first thing to notice is that the URL changed. 

![The address of the search results page in the browser's address bar](../../assets/articles/2024-06-22-anatomy-of-a-web-app-02-databases/toaster-search-results-url.png)

- The protocol is the same
- the domain is the same
- everything after the `.com` is new

The thing to know here is that you can have extra information in a URL. So when the client (your browser) sends a request to the server it will include the entire URL in the request.

If you look closely at the URL you'll see it says `qsearch=toaster` right at the end. That's how the server will know that you are searching for a toaster. 

Let's say you want to search for something more specific such as a `smeg 4-slice toaster`. If you fill that into the search bar and then click search then the URL will show your new search terms. 

## Infinite possibilities!

In part 1 we said that the client requests files, and the server responds with the right files. Things can work like that sometimes, but the real power of the web comes from the fact that the server is smart enough to generate responses on the fly.

Takealot can't predict whether you'll search for "red smeg 4-slice toaster", "orange juice" or "CBD oil". It needs to be able to look at what you are asking for and then generate an appropriate response. 

So the Takealot server can't just store lots of HTML files on disk, it needs to be clever enough to create files on request. And it needs to "know" about all the available products so that it can figure out what to put in the response.

## Enter the Database

You can think of a database as a bunch of spreadsheets where each spreadsheet can refer to other spreadsheets.

If spreadsheets are unfamiliar to you then it would be good to play with them a bit before coming back here.

Here are some free options:

- [Google Sheets](https://www.google.com/sheets/about/) - this is a free, cloud-hosted version of Microsoft Excel
- [Airtable](https://airtable.com/invite/r/svpGJ62f) - Airtable markets itself as a low‒code platform to build next-gen apps.  It's effectively a database and an ecosystem of plugins. It's very handy

So the Takealot server has access to a database full of product information. That database is not going to be a literal spreadsheet, but you can think of the data as being arranged in rows and columns.  

When a request for toasters arrives at the Takealot server, then the server takes that request and it turns it into a database query, it makes use of a special programming language that the database can understand. 

The database then responds to the query with some information. The server then packages that information in a way the client (your browser) can understand and puts it into an HTTP response. 

The client then renders the response for the user.

<div class="wide-diagram" tabindex="0" role="group" aria-label="Diagram, scrolls sideways on small screens" markdown>

``` mermaid
sequenceDiagram
  accTitle: Searching for a toaster. The server queries the database and turns the answer into a page
  participant B as Your browser
  participant S as The Takealot server
  participant D as Database
  Note over B: You use the search box and<br/>button to search for "toaster"
  Note over B: The browser redirects to<br/>https://takealot.com/....&qsearch=toaster
  Note over B: Sends a request to<br/>the server
  B->>S: HTTPS request<br/>qsearch=toaster
  Note over S: Generates a<br/>database query
  S->>D: 
  D->>S: 
  Note over S: Takes the database response<br/>and turns it into something<br/>the client can understand
  Note over S: Sends a response<br/>to the client
  S->>B: HTTPS response<br/>[results.html]
  Note over B: Interprets and executes<br/>the HTML code
```

</div>

---

Here is the next part of the series:  [Anatomy of a web app - part 3 - AJAX](2024-06-22-anatomy-of-a-web-app-03-ajax.md)

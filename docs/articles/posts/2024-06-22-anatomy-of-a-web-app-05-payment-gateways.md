---
date: 2024-07-14
slug: 2024-06-22-anatomy-of-a-web-app-00-toc/05-payment-gateways
tags:
  - web development
  - junior developers
---

# Anatomy of a web app - Part 5 - Payment Gateways

!!! info ""

    This is the fifth and final part of a series of articles that give a high-level overview how web applications work. You can find the rest of the articles in this series [here](2024-06-22-anatomy-of-a-web-app-00-toc.md).

    I originally wrote this series of articles as curriculum content for [Umuzi](https://www.umuzi.org). I'm republishing them here with permission.

In the last part of this series, you learned a bit about authentication and authorization, and you learned that security is HARD. 

<!-- more -->

In this section, we'll be going through the process of "checking out". 

At some point, your shopping cart will be full of things that you want to buy. When you "check out" then you start the process of actually paying for your purchases.

## So you click the checkout button...

When you hit the "Checkout" button then you would start a multi-step process: You would need to confirm your order, choose how you want your things delivered, and set your delivery address.  This is achieved through normal page redirects and HTTP requests. 

Eventually, you get to the last step in the payment process. You click a "pay now" button. You then see a message that asks you to open up your mobile banking app and approve the payment.

So you open up your banking app on your cellphone and log in there. The app asks you if you want to approve the payment, and you say yes.

When you look back at your web browser it shows a message saying that the payment was approved and that your order will be delivered. 

Note: The payment process might be different for different people, it depends on your bank and other choices. 

## What's going on here?

So Takealot is communicating with your mobile phone somehow. And when you click an "approve" button on your mobile phone then your web browser somehow knows that the payment worked... Can you think of how this can all be achieved given what you know?

<div class="wide-diagram" tabindex="0" role="group" aria-label="Diagram, scrolls sideways on small screens" markdown>

``` mermaid
sequenceDiagram
  accTitle: Paying online. Your browser, Takealot, the bank and your cellphone exchange messages until the payment is approved
  participant C as Your cellphone
  participant B as Your browser
  participant S as Takealot's server
  participant K as The bank
  Note over B: You click the "Pay now" button
  B->>S: Your browser sends a<br/>request stating the<br/>intention to pay
  S->>K: Takealot sends a request<br/>to the bank stating the<br/>intention to pay
  K->>S: The bank sends a response<br/>saying that the user needs<br/>to approve the payment on<br/>their mobile device
  S->>B: Takealot sends a response<br/>to the browser saying that<br/>you need to approve<br/>the payment
  Note over B: You are told that you will<br/>need to open up your banking<br/>app and approve the payment
  K->>C: The bank also sends a message to your cellphone so that<br/>your banking app knows about the pending payment
  Note over C: You open your banking app<br/>You log in (maybe with a fingerprint)<br/>You see a message asking you<br/>to approve the payment<br/>You press the "approve" button
  C->>K: Your mobile app sends a message to the bank<br/>saying the payment is approved
  Note over K: The bank transfers<br/>the money
  K->>S: The bank tells Takealot<br/>that the payment<br/>was successful
  S->>B: Takealot then sends a<br/>message to the browser<br/>saying that the payment<br/>was successful
  Note over B: You see a message saying that<br/>the payment was successful
```

</div>

## A few things to notice

This is a vast oversimplification of the process. But it serves to demonstrate a few things:

### Servers can talk to other servers 

In the diagram above, Takealot's server can send messages to the Bank's server and vice versa. The messages they send to each other don't need to contain any HTML or CSS because the messages aren't meant to be directly viewed by humans. The messages just contain the information needed by the software running on the different machines.

This is an example of an API (Application Programming Interface). 

When Takealot sends a message to the bank to get the payment started it would be an HTTPS request, but that request can contain extra data. The data might look like this:

```
{
    cardNumber: 564841318...,
    paymentAmount: 11999,
    time: ...
    paymentReferenceForCustomer: ...
}
```

The bank's server would be programmed to take specific actions based on the information in the request.

### Cellphones can send and receive requests too

When the bank sends a message to your phone then it would be a lot like an HTTP request. In this case, it's called a Push message. 

### Payments can be made safer with multiple forms of authentication

For the payment to go through in this case you would need to have:

- your Takealot username and password
- your cellphone
- your mobile banking app credentials (username and password, or a thumbprint)

## Lies!

We left out a lot of details in the diagram above. It's worth thinking about a little bit:

- How does the Takealot server authenticate with the bank? Or can any old server request payments to be made?
- What is the role of a payment gateway? Have you heard of those?
- How does the bank transfer the money? Is it a simple database update or something else?

## The end

That's the end of this story. We did cover quite a lot of ground and it might have seemed like a bit of a whirlwind tour to a lot of you.  It's a lot of new information.

If it's confusing then go and read up on the parts that you weren't sure of and then come back and re-read this story. With enough time you will understand it.

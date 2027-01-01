---
layout: post
title: "When an encryption upgrade means opening the cabinet"
subtitle: "Chrome can change which certificates it trusts in March. A conveyor controller installed today may still be checking software with the same chip in 2036."
permalink: /When-an-Encryption-Upgrade-Means-Opening-the-Cabinet/
date: 2026-12-06 09:48:57 -0800
source: "Original Content"
author:
  name: Ted Tschopp
  url: https://tedt.org/
  avatar: https://secure.gravatar.com/avatar/a76b4d6291cecb3a738896a971bfb903?s=512&d=mp&r=g
excerpt: "A browser certificate and a conveyor controller can both land on the encryption budget. Only one may require stopping the line and opening a cabinet."
description: "How to tell which cryptography changes need a new certificate, a different key exchange, a firmware update, or a visit to the factory floor."
categories:
  - AI
  - Enterprise Architecture
  - Business
tags:
  - post-quantum cryptography
  - encryption
  - certificate authorities
  - secure boot
  - firmware
image: "/img/2026-12/opening-the-cabinet-hero.webp"
image-alt: "An open control cabinet reveals a red microchip with a keyhole at its center. A conveyor carrying a single package extends to the right."
image-title: "Opening the Cabinet"
image-credits-title: "Opening the Cabinet"
image-credits-URL: "https://tedt.org/img/2026-12/opening-the-cabinet-hero.webp"
image-artist: "Ted Tschopp using ChatGPT"
image-artist-URL: "https://tedt.org/"
image-description: "The keyhole in the conveyor controller’s chip shows where the machine’s trust begins."
image_width: 1672
image_height: 941
mastodon-skip: true
---

Imagine a warehouse on a Monday morning. At the shipping desk, a clerk opens the carrier’s website to print a label. Across the room, a conveyor controller restarts and checks its software before it lets the belt move. Both machines have to answer a question about trust. If the answer changes, one repair might be finished at a keyboard. The other might have to wait until someone can open a cabinet while the belt is stopped.

Put both jobs on a budget under “upgrade encryption” and you lose the most expensive piece of information. **Who can change what the machine trusts, and how do they get that change into the machine?**

That question acquired a date this week. On Dec. 3, Google announced that Chrome intends to stop trusting certain certificate authorities on March 15, 2027. The day before, the U.S. National Security Agency advised operators of national security systems to accelerate their move to post-quantum cryptography. It singled out equipment whose firmware verification may be difficult to change after purchase. A company can act on the browser announcement and ask its equipment suppliers for evidence today. Whether it needs to buy hardware is a question about the equipment it owns. [Chrome’s announcement](https://blog.google/security/keeping-https-connections-safe-in-chrome/) · [NSA’s guidance and its scope](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

## Try the math with eight visual tools

Start with a letter you can move with your finger. By the last experiment you’ll send a bit through a little numerical noise and see exactly when the receiver reads it wrong. Each tool opens with a worked example. The dates follow the public history of the ideas and standards. Some protect messages, some help two people agree on a secret, and a modern connection can use both.

1. **Before computers.** Turn the [Cipher Wheel](https://tools.tedt.org/cipher-wheel.html) until Z wraps around to A. Then try rearranging a message. In one case the letters change, in the other they keep their names and move seats.
2. **1976 · Diffie–Hellman.** Give two people different private hop counts on the [Shared Secret Clock](https://tools.tedt.org/shared-secret-clock.html). Exchange only their public numbers and watch both routes land on the same spot.
3. **1977 · DES.** In [DES Halves](https://tools.tedt.org/des-halves.html), split a row of switches in two. Mix one half into the other, swap them, then walk backward to recover the original row. This small model shows the reversible trick inside the retired Data Encryption Standard.
4. **1977–78 · RSA.** Pick two small prime numbers in [RSA Clock](https://tools.tedt.org/rsa-clock.html). Trace one number around the dial with the public key, then bring it back with the private key. The small dial lets you see every remainder.
5. **1985 · Elliptic curves.** Plot a few moves on [Curve Steps](https://tools.tedt.org/curve-steps.html). The public value is now a point on a grid. You can watch two people arrive at the same point by different routes.
6. **2001 · AES.** Select a byte in [AES Mosaic](https://tools.tedt.org/aes-mosaic.html). Follow its row as it shifts, then see which four bytes contribute to one new byte when a column mixes. The grid runs the actual AES-128 example.
7. **2015 · ChaCha20 and Poly1305 profile.** In [ChaCha Mixer](https://tools.tedt.org/chacha-mixer.html), eight switches hide a letter. Apply the same mask again to recover it. Then step through the additions, flips, and rotations that help make the mask. Poly1305 supplies a separate check on the message.
8. **2024 · Post-quantum standards.** Add a little noise in [Lattice Rounding](https://tools.tedt.org/lattice-rounding.html). The receiver can still read the bit. Keep turning it up until you find the boundary. This small example opens a window onto the arithmetic behind ML-KEM.

## What happens when you print a shipping label?

Think about the address on that label. You want the carrier to read it. You also want to know you sent it to the carrier, and that nobody changed the street number along the way. The browser and the carrier use a protocol called Transport Layer Security (TLS) to do those jobs before the label comes out of the printer. [The TLS 1.3 specification](https://www.rfc-editor.org/info/rfc9846/)

Start with the address itself. **Symmetric encryption** uses the same secret key to encrypt and decrypt data. The Advanced Encryption Standard (AES) is widely used for this job. In a mode called GCM, it also produces a short authentication tag. The receiver checks that tag before accepting the message. Change a byte on the wire and the check should fail. Send the same address twice with the same key and a fresh, unique nonce each time, and the encrypted bytes change. A nonce is a value used once with that key. It can travel in the open. Try sealing a made-up address twice, then change a byte and see what the recipient can recover. [Message Seal](https://tools.tedt.org/message-seal.html) · [NIST’s GCM specification](https://csrc.nist.gov/pubs/sp/800/38/d/final)

How did a browser that has never visited the carrier get a secret it shares with the carrier? In a common TLS handshake, each side keeps a private value and sends a public value. Each can combine its own private value with the other side’s public one to arrive at the same secret. Someone listening sees both public values. The design relies on it being impractical for that observer to work backward from the public values to the secret. TLS uses that secret and the handshake record to derive separate traffic keys for each direction. **Key agreement** is the step that gives encryption something secret to work with. [Key Agreement](https://tools.tedt.org/key-agreement.html) · [TLS 1.3 key schedule](https://www.rfc-editor.org/info/rfc9846/)

There’s still a problem. You can establish a perfectly private connection to the wrong party. So the carrier presents a **certificate**, a signed statement that associates its domain name with a public key. An issuing authority signs that statement. The browser checks the name, dates, signatures and a path back to an authority it already trusts. The carrier also proves during the handshake that it controls the corresponding private key. Copying a public certificate off a website gives you something to show people. It doesn’t give you the ability to make that proof. [Certificate Chain](https://tools.tedt.org/certificate-chain.html) · [TLS certificate authentication](https://www.rfc-editor.org/info/rfc9846/)

## The key with the March deadline

Key agreement and digital signatures both use pairs of mathematically related keys. That family of methods is called **public-key cryptography**. You can hand someone your public key. What they can do with it depends on which job it was made for.

The name **P-256** identifies an elliptic curve, a particular mathematical setting in which cryptographic operations can be performed. A curve can be used for different jobs. Elliptic-curve Diffie–Hellman (ECDH) uses a curve for key agreement. The Elliptic Curve Digital Signature Algorithm (ECDSA) uses one for digital signatures. When you see “P-256” on an inventory, you still need to know whose key it is and what it does.

Chrome’s announced March 15 change concerns **ECDSA P-256 keys belonging to certificate authorities**. Consider a site with a P-384 key whose issuing authority uses P-256. Changing the site’s key again would leave the affected authority in the chain. The operator needs the issuer or hosting provider to supply a replacement certificate with a chain Chrome will continue to trust. Then someone needs to install and test it. Now reverse the example. Give the site a P-256 key and use P-384 for every authority in the path. The site key alone does not trigger this particular distrust rule. Google separately encourages operators to migrate their own P-256 keys. P-384 is another classical curve. A chain that clears the March check still leaves the longer-term move to post-quantum authentication ahead. [Chrome Security Team](https://blog.google/security/keeping-https-connections-safe-in-chrome/)

There’s a real issuer against which to check that reasoning. Let’s Encrypt says its elliptic-curve roots and intermediates use P-384. The site key it certifies can be P-256 or P-384, depending on what the customer’s certificate software requests. A spreadsheet that records only “site uses P-256” cannot tell the operations team whether the March change affects that site. Ask for the chain a customer’s browser can actually build. Then test the replacement on the clients your customers use. [Let’s Encrypt’s algorithm plans](https://letsencrypt.org/2026/12/03/crypto-algorithms.html)

## What did AI change?

On Nov. 30, the Cryptography Incident Review Group published its assessment of Anthropic’s AI-assisted research into *lattices*. Picture points arranged in a repeating grid. The mathematics used in actual systems involves many dimensions and much harder problems than the grid you can draw on paper. Certain cryptographic schemes rely on the difficulty of solving those problems, even for an attacker with a large quantum computer. The schemes themselves run on conventional computers. [Cryptography Incident Review Group assessment](https://cirg.org/statements/1/) · [NIST’s ML-KEM standard](https://csrc.nist.gov/pubs/fips/203/final)

What the researchers found concerned how the work required for a particular quantum attack grows as a mathematical problem gets larger. An improvement in that growth rate can matter enormously to mathematics. It can also leave the work required at the sizes people actually use far beyond practical reach. For the two current NIST standards it examined, the review group estimated that the new method actually requires more computation than previously known methods. It recommended continuing the transition. Separately, U.S. agencies said AI companies had disclosed discoveries affecting some cryptography in use. Their joint assessment found no immediate, widespread threat from those discoveries. The public statements do not establish that a single discovery explains all of this week’s announcements. [CIRG assessment](https://cirg.org/statements/1/) · [Joint government statement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)

In an earlier essay about a map of possible data center sites, the question was which decisions the map could support. The same question applies here. A browser maker can tell you when a customer will see a warning. A cryptographer can estimate the work a calculation would take. Neither has inspected the controller in your warehouse. [The Map Is Not the Decision]({% link _posts/AI/2026-04-26-The-Map-Is-Not-the-Decision.md %})

Two similar-looking names matter here. **ML-KEM** lets two parties establish a shared secret. One publishes an encapsulation key. The other uses it to produce a fresh shared secret and a small package it sends back. The holder of the private decapsulation key recovers the same secret from that package. A hybrid TLS exchange combines contributions from a classical method and a post-quantum method when deriving the connection’s keys. **ML-DSA** answers a different question. It lets a signer attach a signature to data and lets a recipient verify that signature with a public key. Someone can read signed material if it has been sent in the clear. [Explore the key exchange](https://tools.tedt.org/key-agreement.html) · [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST FIPS 204](https://doi.org/10.6028/NIST.FIPS.204)

For a records officer, the timetable starts when the information crosses the network. A shipment address might be useful for a short time. A design drawing could still be valuable in fifteen years. If somebody records the encrypted traffic today, a future ability to recover its session keys could expose the old drawing. Changing tomorrow’s connections will protect tomorrow’s traffic. It cannot recall a copy somebody already kept. That gives an enterprise a reason to examine key establishment for its longest-lived secrets even when its certificates clear the browser deadline. [NSA migration guidance](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

## Back at the conveyor

When the controller powers up, what tells it that the first program it loads is one the manufacturer authorized? Something has to be trusted before there is software running to make that judgment. That starting point is the **root of trust**. It can include code fixed in the chip and a trusted public key, or a fingerprint of one. The manufacturer signs a firmware image using a private key. The device uses its trusted verification mechanism to check the image before handing it control. In the tool, SHA-256 computes a fixed-length fingerprint of the signed bytes. Anybody can calculate a fresh fingerprint after editing a file. Producing a signature that the device accepts for those new bytes requires the signing key.

The signer can still ship a bug. A perfectly signed image might also be too old for this machine. In the firmware tool, try the older release and watch the signature check and the device’s version check return different answers. [Try the firmware verifier](https://tools.tedt.org/firmware-trust.html) · [OpenTitan’s documented boot chain](https://opentitan.org/book/doc/security/specs/secure_boot/)

Here is where a seemingly small distinction gets expensive. A device might allow the owner to install a new signing key. Can the first verifier also learn a new *algorithm*? If its instructions are fixed in silicon and recognize only the old signature format, putting a new public key in a file cannot teach it to verify the new format. A later software stage may add another check. The operator still needs to know what protects that later stage on the way into it.

NXP offers a concrete example of how a manufacturer can address this at design time. On Dec. 1 it described new MCX N T microcontrollers with immutable boot support for both classical and post-quantum signatures. NXP says the new chips fit the corresponding board designs. Some configurations still require changes to the software, including those that use certain built-in chip functions. A manufacturer designing next year’s controller can consider a different component while retaining much of the board design. An operator with a cabinet full of installed controllers still needs an approved field procedure, a supported part and time to do the work. The product announcement gives the buyer a question to ask. It supplies no estimate of that buyer’s replacement bill. [NXP’s device announcement](https://www.nxp.com/company/about-nxp/smarter-world-blog/BL-MCXN-POST-QUANTUM-SECURITY)

## Before you fund a replacement

Start with one public service and one long-lived device. For the service, ask the person who operates it to show the certificate path, identify the affected authority if there is one, and name who can issue, install and test a replacement. Give the key-exchange question to the person responsible for the connection. Ask the data owner how long the information has to stay private. Those answers can produce different priorities for the very same website.

For the device, put the model, hardware revision and expected retirement date on the purchase record. Ask the supplier to demonstrate an authorized transition on that revision. Which stage checks the new signature? What does the device do with an image that fails? If an update is interrupted, how does the crew recover? A successful demonstration can keep equipment in service. An unanswered question belongs with a named owner and a date for obtaining evidence. A documented hardware limit belongs with the people who schedule outages and approve capital. You can rehearse those decisions with a fictional inventory in the [Crypto Change Planner](https://tools.tedt.org/change-planner.html).

Give finance the field assumptions. Suppose the approved procedure takes two technicians two hours per cabinet. Across twelve cabinets that is 48 technician-hours before travel. It tells you little about lost production. Two crews can work in parallel, and one scheduled stop might cover several cabinets. A supplier who demonstrates a remote update on the installed revision can change that calculation more than a discount on the replacement chips.

That last handoff is the part I’d put on the meeting agenda. In earlier writing about AI and cyber risk, I asked what happens when a supplier controls the platform and the business still owns the consequence. This week gives that question a physical address. Before the next controller goes into the cabinet, ask the person signing the purchase order to find the person who will be able to change what it trusts ten years from now. It’s a much easier conversation while the cabinet is still open. [Cyber+AI: Why Every Business Needs to Rethink Risk, Resilience, and Readiness]({% link _posts/AI/2026-05-29-Cyber-AI-Why-Every-Business-Needs-to-Rethink-Risk-Resilience-and-Readiness.md %})

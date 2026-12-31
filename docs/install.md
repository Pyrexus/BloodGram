# Installing BloodGram

BloodGram needs Blood 0.0.28. It is not in a registry: a project names this repository and a tag in its `package.blood`. Blood asks you to approve what every package may do, so the lists of `caps` and `grants` belong to it.

> The tag `v0.1.0` does not exist yet. Until the release, write `rev: ".."` with the full hash of a commit in place of `tag: "v0.1.0"`.

## A bot

```
Package {
    name: "my_bot"
    version: "0.1.0"
    src: "src"
    entry: "my.bot.main"
    deps: [
        Dep { name: "bloodgram", source: .Git { url: "https://github.com/Pyrexus/BloodGram.git", tag: "v0.1.0", path: "bot" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio] }
        Dep { name: "http", source: .Blood, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Dep { name: "tls.awslc", source: .Blood, caps: [.Fs, .Random], allow_ffi: true }
    ]
    grants: [
        Grant { via: ["bloodgram", "http", "schedule"], source: .Blood, caps: [.Clock] }
        Grant { via: ["bloodgram", "http", "tls"], source: .Blood, caps: [.Fs] }
        Grant { via: ["bloodgram", "http", "tls.io"], source: .Blood, caps: [.Fs, .Net] }
    ]
}
```

Put [echo.blood](../examples/src/echo.blood) into `src/`, change its `namespace` to `my.bot`, then:

```sh
blood pkg lock
blood check
BOT_TOKEN=... blood run
```

## An account

```
Package {
    name: "my_client"
    version: "0.1.0"
    src: "src"
    entry: "my.account.main"
    deps: [
        Dep { name: "bloodgram.client", source: .Git { url: "https://github.com/Pyrexus/BloodGram.git", tag: "v0.1.0", path: "client" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio, .Tty] }
        Dep { name: "bloodgram.mtproto", source: .Git { url: "https://github.com/Pyrexus/BloodGram.git", tag: "v0.1.0", path: "mtproto" }, caps: [.Clock, .Net, .Random, .Scheduler] }
        Dep { name: "bloodgram.tl", source: .Git { url: "https://github.com/Pyrexus/BloodGram.git", tag: "v0.1.0", path: "tl" }, caps: [] }
        Dep { name: "bloodgram", source: .Git { url: "https://github.com/Pyrexus/BloodGram.git", tag: "v0.1.0", path: "bot" }, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio] }
    ]
    grants: [
        Grant { via: ["bloodgram", "http"], source: .Blood, caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["bloodgram", "http", "schedule"], source: .Blood, caps: [.Clock] }
        Grant { via: ["bloodgram", "http", "tls"], source: .Blood, caps: [.Fs] }
        Grant { via: ["bloodgram", "http", "tls.io"], source: .Blood, caps: [.Fs, .Net] }
    ]
}
```

Begin with [account.blood](../examples/src/account.blood) and [Using an account](client.md).

## Storage in a database

Add the package of your database next to `bloodgram`, with the same `url` and `tag`: `bloodgram.sqlite` at `storage/sqlite`, `bloodgram.redis` at `storage/redis`, or `bloodgram.postgres` at `storage/postgres`. `blood pkg lock` names the grants that are missing. Then write, for example, `bloodgram.sqlite.Storage("bot.db")` in place of `bloodgram.Storage.Memory`, and add `bloodgram.StorageError` to the failures of `main`.

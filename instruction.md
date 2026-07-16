We have kept an Apache-style access log at `/app/access.log`. Please go through it
and prepare a small JSON summary of the traffic, and save that summary at
`/app/report.json`.

Keep the output as one single JSON object having only these three keys:

1. `total_requests` - put an integer here, which is the total count of request
   lines in the log. Skip any blank line while counting.
2. `unique_ips` - put an integer here, which is how many different client IPs are
   there. The client IP is the very first value in each line.
3. `top_path` - put a string here, which is the path that was requested the most
   number of times. The path is the one that comes inside the request part, i.e.
   the `"METHOD path HTTP/x.y"` portion of the line.

Only these three keys should be there in the file, nothing extra, and all the
values must be worked out from `/app/access.log`. Make sure `/app/report.json`
stays valid JSON.

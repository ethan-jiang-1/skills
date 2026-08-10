local function split_fragment(target)
  local path, fragment = target:match("^(.-)(#.*)$")
  if path then
    return path, fragment
  end
  return target, ""
end

local function is_external(target)
  return target:match("^%a[%w+.-]*:") or target:match("^//")
end

function Link(element)
  local path, fragment = split_fragment(element.target)
  if is_external(path) then
    return element
  end

  local lower_path = path:lower()
  if lower_path:sub(-3) == ".md" then
    element.target = path:sub(1, -4) .. ".pdf" .. fragment
  elseif lower_path:sub(-9) == ".markdown" then
    element.target = path:sub(1, -10) .. ".pdf" .. fragment
  end
  return element
end
